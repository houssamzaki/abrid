"""Offline, edition-scoped answers for the first ABRID citizen workflow."""
import argparse
import re
import sqlite3
import sys
from pathlib import Path

from corpus import digest, jsontext
from retrieve import normalize, readonly, search

DOCUMENT = "ma-4b5e910545336cc9d66e0a4f9af648f1b10f1c9dfb97059e610751783d2ad7ed"
ARTICLE = "caab8573a1f9b002a0746b4199ed98e9e3dea46b07aa42dde717a29bab7d348f"
LAW = "https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf"
GUIDE = "https://www.cndp.ma/wp-content/uploads/2025/07/fiche_CNDP_Prospection_RT_fr.pdf"

FR_SMS = r"sms (?:publicitaires|promotionnels|commerciaux)"
FR_ADS = rf"(?:des {FR_SMS}|de la pub(?:licite)? par sms)"
FR_CONSENT = r"(?:(?:mon|le|notre) )?(?:accord|consentement(?: prealable)?|autorisation)"
FR_ACTION = (
    rf"(?:m')?envoyer {FR_ADS}"
    r"|utiliser mon numero (?:de telephone|de portable) (?:pour (?:du |le )?marketing"
    r"|pour (?:de la )?publicite(?: par sms)?|pour (?:de la )?pub par sms|a des fins de prospection)"
)

# shortcut: closed patterns for one workflow, expand only against reviewed intent cases.
SMS_QUESTION = {
    "en": re.compile(
        r"(?:in morocco,? )?(?:(?:can|may) (?:a |the )?(?:company|business|shop|companies|businesses) "
        r"(?:always )?(?:use (?:my|your|a|someone's) (?:phone|mobile|cell) number for (?:sms |text )?marketing"
        r"|send (?:me )?(?:marketing|promotional|advertising) (?:sms|texts|text messages)"
        r"|text (?:me )?ads)"
        r"|(?:is|are) (?:unsolicited )?(?:marketing|promotional|advertising) (?:sms|texts|text messages) (?:legal|allowed))"
        r"(?: without (?:my |your |prior )?(?:permission|consent))?(?: in morocco)?"
    ),
    "fr": re.compile(
        r"(?:au maroc,? )?(?:"
        r"(?:(?:(?:est-ce qu')?une (?:entreprise|societe|boutique) "
        r"(?:peut(?:-elle)? |a(?:-t-elle)? le droit d(?:e |'))|est-ce legal d(?:e |'))"
        rf"(?:toujours )?(?:{FR_ACTION})"
        rf"|(?:les {FR_SMS} sont-ils|est-ce que les {FR_SMS} sont) (?:autorises|legaux))"
        rf"(?: sans (?:{FR_CONSENT}|me demander mon avis))?"
        rf"|faut-il {FR_CONSENT} pour (?:recevoir|envoyer) {FR_ADS}"
        r")(?: au maroc)?"
    ),
}

BOUNDARIES = {
    "court": r"\b(?:will i win|chances of winning|what will the (?:judge|court)|vais-je gagner|chances de gagner|que decidera le juge)\b",
    "advice": r"\b(?:should i sue|can i sue|what should i do|my case|legal advice|dois-je (?:poursuivre|porter plainte)"
              r"|puis-je poursuivre|je peux porter plainte|que dois-je faire|dans mon cas|conseil juridique)\b",
    "jurisdiction": r"\b(?:gdpr|rgpd|(?:french|us|uk|european) law|loi (?:francaise|americaine|europeenne)"
                    r"|(?:in|en) (?:france|spain|espagne|algeria|algerie)|in the (?:us|uk|eu))\b",
    "current": r"\b(?:today|currently|current law|in force|as of|en vigueur|actuellement|aujourd'hui|a ce jour)\b",
}

MESSAGES = {
    "en": {
        "court": "I can explain general Moroccan legal rules. Court outcomes are outside this tool's scope.",
        "advice": "I can explain general Moroccan legal rules. For advice on a specific case, speak with a qualified legal professional.",
        "jurisdiction": "This tool covers Moroccan law. I don't have an answer for that jurisdiction.",
        "current": "I haven't verified current applicability for this question.",
        "unsupported": "I don't have enough reviewed evidence to answer that. This prototype covers the general rule for advertising texts (SMS) in Morocco.",
        "rule": "If you mean advertising texts (SMS), the usual rule in the reviewed sources is that a company needs your permission first.",
        "exception": "Article 10 describes an exception for email. CNDP guidance also discusses SMS for similar products or services when the same company got your number directly from you during a sale or service. You must be given a simple way to opt out.",
        "limit": "This is general information from the 2009 edition. Current applicability and any sector-specific rules still need verification.",
        "article": "Law 09-08, Article 10, French edition of 5 March 2009, PDF pp. 9–10",
        "guidance": "CNDP guidance",
    },
    "fr": {
        "court": "Je peux expliquer les règles générales du droit marocain. La prédiction d'un jugement dépasse le cadre de cet outil.",
        "advice": "Je peux expliquer les règles générales du droit marocain. Pour un conseil sur un cas précis, adressez-vous à un professionnel du droit qualifié.",
        "jurisdiction": "Cet outil couvre le droit marocain. Je n'ai pas de réponse pour cette autre juridiction.",
        "current": "Je n'ai pas vérifié quelles règles sont actuellement applicables à cette question.",
        "unsupported": "Je n'ai pas assez de sources vérifiées pour répondre. Ce prototype couvre la règle générale sur les SMS publicitaires au Maroc.",
        "rule": "D’après les sources consultées, une entreprise doit en règle générale obtenir votre accord avant de vous envoyer des SMS publicitaires.",
        "exception": "L'article 10 décrit une exception pour le courrier électronique. La CNDP l'évoque aussi pour des SMS sur des produits ou services similaires quand la même entreprise a obtenu votre numéro directement auprès de vous lors d'une vente ou d'une prestation. Vous devez pouvoir vous y opposer facilement.",
        "limit": "Cette information générale repose sur l'édition de 2009. Son applicabilité actuelle et les éventuelles règles sectorielles restent à vérifier.",
        "article": "Loi 09-08, article 10, édition française du 5 mars 2009, PDF p. 9–10",
        "guidance": "Fiche de la CNDP",
    },
}


def answer(db, question, *, reply_language=None):
    query = " ".join(normalize(question).replace("’", "'").split()).rstrip("?.! ")
    matched = next((lang for lang, pattern in SMS_QUESTION.items() if pattern.fullmatch(query)), None)
    language = reply_language or matched
    if not language:
        french = re.search(
            r"\b(?:au maroc|sms publicitaires|entreprise|societe|boutique|puis-je|dois-je|mon numero|vais-je"
            r"|en vigueur|en france|rgpd|loi|ou envoyer|faut-il|est-ce|aujourd'hui|je peux)\b", query
        )
        language = "fr" if french else "en"
    copy = MESSAGES[language]
    for reason, pattern in BOUNDARIES.items():
        if re.search(pattern, query):
            return copy[reason]

    if not matched:
        return copy["unsupported"]

    # The supported intent maps to a French retrieval query in the pinned edition.
    hits = search(db, "prospection directe consentement préalable automate courrier électronique",
                  document_id=DOCUMENT, status="unknown", mode="keyword", k=10)
    for passage in hits:
        if passage.get("chunk_id") != ARTICLE or passage.get("source_url") != LAW:
            continue
        identity = [passage[key] for key in ("document_id", "page_start", "page_end", "article_number", "text")]
        if digest(jsontext(identity).encode()) != ARTICLE:
            continue
        article = f"[{copy['article']}]({passage['citation']})"
        guidance = copy["guidance"]
        return (
            f"{copy['rule']} {article} · [{guidance}, p. 1]({GUIDE}#page=1)\n\n"
            f"{copy['exception']} {article} · [{guidance}, p. 1]({GUIDE}#page=1) · [{guidance}, p. 2]({GUIDE}#page=2)\n\n"
            f"{copy['limit']}"
        )
    return copy["unsupported"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reply-language", choices=MESSAGES)
    parser.add_argument("index", type=Path)
    parser.add_argument("question", nargs="?", help="read from standard input if omitted")
    args = parser.parse_args()
    question = args.question if args.question is not None else sys.stdin.read()
    try:
        with readonly(args.index) as db:
            print(answer(db, question, reply_language=args.reply_language))
    except (OSError, sqlite3.Error, ValueError, KeyError, TypeError):
        parser.exit(2, "Unable to read the reviewed ABRID index.\n")
