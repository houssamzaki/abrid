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

# shortcut: lexical slots cover reviewed direct-marketing intents, validate against independent questions before expanding.
MARKETING = (
    r"\b(?:prospection|marketing|demarchage|promos?|promotions?|pubs?|publicit\w*|promotionnel\w*|"
    r"commerci\w*|offres?|ads?|advert\w*|promotional|solicitation|offers?)\b"
)
SMS_CHANNEL = (
    r"\b(?:sms|textos?|texts?|text messaging|messages? (?:textuels?|textes?)|"
    r"(?:phone|mobile|cell) number|numero (?:de telephone|de portable|de mobile)|portable)\b"
)
ELECTRONIC_CHANNEL = (
    r"\b(?:e-?mails?|courriels?|courriers? electroniques?|messagerie electronique|"
    r"(?:messages?|prospection) electroniques?|electronic (?:messages?|mail|marketing))\b"
)
EDITION = r"\b(?:article 10|(?:loi|law) (?:n[°o] ?)?09[-.]08|(?:edition|version|texte|text) (?:de |of |from )?2009)\b"
INTENTS = {
    "source": (
        r"\b(?:sur quelle page|quel(?:le)? (?:article|disposition|passage)|"
        r"ou (?:lire|trouver|consulter|publie|explique)|"
        r"which (?:article|page|provision)|where (?:can|is|does|to) (?:i |the )?(?:find|read|see|law))\b"
    ),
    "exception": (
        r"\b(?:exception|derogation|ventes?|achats?|achete|client(?:e|s|es)?|prestations?|similaires?|"
        r"analogues?|purchases?|bought|customers?|previous sale|prior sale|similar|same seller)\b"
    ),
    "opt_out": r"\b(?:oppos\w*|opt[ -]?out|unsubscribe|desinscri\w*|desabonn\w*|arreter|stop|refuser|refus|ne plus recevoir)\b",
    "rule": (
        r"\b(?:consent\w*|accord|autorisation|autorise\w*|lega(?:l|le|les|ux)|permis|"
        r"a(?:-t-(?:il|elle))? le droit|faut-il|peut(?:-on|-il|-elle)?|can|may|allow\w*|accep\w*|"
        r"permitted|(?:without|need|prior) permission)\b"
    ),
}

BOUNDARIES = {
    "court": r"\b(?:will i win|chances of winning|what will the (?:judge|court)|vais-je gagner|chances de gagner|que decidera le juge)\b",
    "advice": r"\b(?:should i sue|can i sue|what should i do|my case|legal advice|dois-je (?:poursuivre|porter plainte)"
              r"|puis-je poursuivre|je peux porter plainte|que dois-je faire|dans mon cas|conseil juridique)\b",
    "jurisdiction": r"\b(?:gdpr|rgpd|(?:french|us|uk|european) law|loi (?:francaise|americaine|europeenne)"
                    r"|(?:in|en) (?:france|spain|espagne|algeria|algerie)|in the (?:us|uk|eu))\b",
    "current": (
        r"\b(?:today|currently|current law|in force|as of|still (?:appl\w*|legal|valid)|"
        r"en vigueur|actuellement|aujourd'hui|a ce jour|toujours (?:applicable|valable)|"
        r"projet (?:de loi|\d+\.\d+)|draft (?:law|bill)|reform\w*|amend\w*|abrog\w*|"
        r"(?:en|depuis|pour|in|since|for) 20[1-9]\d)\b"
    ),
    "unsupported": (
        r"\b(?:whatsapp|messenger|telegram|signal|instagram|facebook|fax|telecopieur|appels?|calls?|"
        r"amendes?|fines?|penalties|sanctions?|indemni\w*|dedommag\w*|dommages|damages|compensation|"
        r"numero court|short code|mon operateur|my carrier|my operator|"
        r"(?:sms|textos?|messages?) (?:de livraison|de confirmation|transactionnels?)|"
        r"(?:delivery|confirmation|transactional) (?:sms|texts?|messages?)|"
        r"(?:revendre|vendre|sell|resell) (?:mes |my |the )?(?:donnees|data|numero|phone number))\b"
    ),
}

MESSAGES = {
    "en": {
        "court": "I can explain general Moroccan legal rules. Court outcomes are outside this tool's scope.",
        "advice": "I can explain general Moroccan legal rules. For advice on a specific case, speak with a qualified legal professional.",
        "jurisdiction": "This tool covers Moroccan law. I don't have an answer for that jurisdiction.",
        "current": "I haven't verified current applicability for this question.",
        "unsupported": "I don't have enough reviewed evidence to answer that. This prototype covers the general rule for advertising texts (SMS) in Morocco.",
        "rule": "For advertising texts (SMS), the usual rule in the reviewed sources is that a company needs your permission first. You must express free, specific and informed agreement to marketing through that channel, even if the company already has your number for another purpose.",
        "exception": "Article 10 describes a narrow exception for email. The same seller must have lawfully obtained the contact details directly from the recipient during a sale or service, promote similar offerings, and give a clear, easy way to opt out at collection and in every marketing email. CNDP guidance also discusses the prior-sale exception for SMS.",
        "opt_out": "CNDP guidance says you can object to direct marketing free of charge and the advertiser must make this easy, for example through a contact or unsubscribe link. The statutory email rule allows the cost of transmitting the refusal.",
        "source": "See the French edition of Article 10 and the CNDP guide to direct marketing by SMS and email.",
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
        "rule": "D’après les sources consultées, une entreprise doit en règle générale obtenir votre accord avant de vous envoyer des SMS publicitaires. Le consentement doit être exprimé, libre, spécifique et éclairé pour ce canal, même si l’entreprise possède déjà votre numéro pour un autre usage.",
        "exception": "L’article 10 prévoit une exception limitée au courrier électronique. Le même fournisseur doit avoir obtenu les coordonnées légalement et directement auprès du destinataire lors d’une vente ou d’une prestation, proposer des produits ou services similaires et offrir un moyen clair et simple de s’opposer à cet usage dès la collecte et dans chaque courriel publicitaire. La fiche de la CNDP évoque aussi cette exception après une vente pour les SMS.",
        "opt_out": "Selon la fiche de la CNDP, vous pouvez vous opposer gratuitement à la prospection et l’annonceur doit vous faciliter la démarche, par exemple avec un contact ou un lien de désinscription. Pour le courrier électronique, l’article 10 réserve les éventuels frais de transmission du refus.",
        "source": "Consultez l’édition française de l’article 10 et la fiche de la CNDP sur la prospection par SMS et courrier électronique.",
        "limit": "Cette information générale repose sur l'édition de 2009. Son applicabilité actuelle et les éventuelles règles sectorielles restent à vérifier.",
        "article": "Loi 09-08, article 10, édition française du 5 mars 2009, PDF p. 9–10",
        "guidance": "Fiche de la CNDP",
    },
}


def marketing_intent(query):
    intent = next((name for name, pattern in INTENTS.items() if re.search(pattern, query)), None)
    if intent is None:
        return None

    sms = re.search(SMS_CHANNEL, query)
    edition = re.search(EDITION, query)
    electronic = re.search(ELECTRONIC_CHANNEL, query)
    marketing = re.search(MARKETING, query)
    edition_lookup = edition and (electronic or intent == "source" and marketing)
    if not (sms or edition_lookup):
        return None
    if not (marketing or intent == "exception" and sms and electronic):
        return None
    return intent


def answer(db, question, *, reply_language=None):
    query = " ".join(normalize(question).replace("’", "'").split()).rstrip("?.! ")
    if reply_language is None:
        french = re.search(
            r"\b(?:au maroc|publicitaires?|prospection|entreprise|societe|boutique|puis-je|dois-je|numero|"
            r"en vigueur|en france|rgpd|loi|faut-il|est-ce|aujourd'hui|je peux|pour|des|un|une|les|"
            r"ou envoyer|courriels?|demarchage|textos?)\b", query
        )
        reply_language = "fr" if french else "en"
    copy = MESSAGES[reply_language]
    for reason, pattern in BOUNDARIES.items():
        if re.search(pattern, query):
            return copy[reason]

    intent = marketing_intent(query)
    if intent is None:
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
        guide_intro = f"[{copy['guidance']}, p. 1]({GUIDE}#page=1)"
        guide_rights = f"[{copy['guidance']}, p. 2]({GUIDE}#page=2)"
        paragraphs = {
            "rule": f"{copy['rule']} {article} · {guide_intro}",
            "exception": f"{copy['exception']} {article} · {guide_intro}",
            "opt_out": f"{copy['opt_out']} {guide_rights} · {article}",
            "source": f"{copy['source']} {article} · {guide_intro}",
        }
        order = {
            "rule": ("rule", "exception", "opt_out"),
            "exception": ("exception", "rule", "opt_out"),
            "opt_out": ("opt_out", "rule"),
            "source": ("source", "exception", "opt_out"),
        }
        return "\n\n".join([*(paragraphs[key] for key in order[intent]), copy["limit"]])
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
