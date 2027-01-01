export const BRAND_LINKS = {
  sggBo5714: 'https://www.sgg.gov.ma/BO/bo_fr/2009/bo_5714_fr.pdf#page=192',
  cndpFrArt10: 'https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=9',
  cndpFrArt7: 'https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf#page=7',
  cndpArArt7: 'https://www.cndp.ma/wp-content/uploads/2022/08/Loi-09-08-Ar.pdf#page=8',
  cndpSmsGuide1: 'https://www.cndp.ma/wp-content/uploads/2025/07/fiche_CNDP_Prospection_RT_fr.pdf#page=1',
  cndpSmsGuide2: 'https://www.cndp.ma/wp-content/uploads/2025/07/fiche_CNDP_Prospection_RT_fr.pdf#page=2',
  cndpFramework: 'https://www.cndp.ma/textes-et-lois/',
  justiceBudget2027: 'https://www.chambredesrepresentants.ma/system/files/documents/RapportBudgetJustice.pdf#page=82',
  law3108: 'https://dgssi.gov.ma/sites/default/files/legislative/brochure/2023-07/loi%2031-08.pdf#page=5',
}

export const COPY = {
  fr: {
    langName: 'FR',
    switchLangLabel: 'Switch to English',
    skipToContent: 'Aller au contenu principal',
    nav: {
      menu: 'Menu',
      close: 'Fermer',
      items: [
        { label: 'Démo juridique', path: '/demo' },
        { label: 'Sources & Méthode', path: '/sources' },
        { label: 'Offres', path: '/pricing' },
        { label: 'FAQ', path: '/faqs' },
        { label: 'Contact', path: '/contact' },
      ],
    },
    hero: {
      eyebrow: 'Information juridique marocaine · Prototype vérifié',
      title: 'Le droit marocain, clair et sourcé.',
      subtitle:
        'Posez une question du quotidien sur la protection des données personnelles et obtenez une réponse courte, reliée aux textes officiels et transparente sur ses limites.',
      primaryCta: 'Tester la démo SMS',
      secondaryCta: 'Voir comment ça marche',
      disclaimer:
        'ABRID est un outil d’information juridique. Ce n’est ni un cabinet d’avocats ni un substitut à un conseil juridique qualifié.',
    },
    steps: {
      title: 'Comment fonctionne ABRID.',
      subtitle: 'Des éditions officielles vérifiées jusqu’à une réponse honnête.',
      items: [
        {
          title: 'Sources officielles',
          text: 'Chaque passage indexé provient de PDF officiels vérifiés par empreinte SHA-256 (SGG, CNDP, textes publiés au Bulletin officiel).',
        },
        {
          title: 'Citations précises',
          text: 'Les explications distinguent le texte de l’article, son édition, sa date de publication et les guides du régulateur.',
        },
        {
          title: 'Abstention honnête',
          text: 'Si la preuve manque ou si le statut en vigueur aujourd’hui n’est pas vérifié, ABRID le dit clairement au lieu d’inventer.',
        },
      ],
    },
    demo: {
      eyebrow: 'Prototype UX · Réponses sourcées (Loi 09-08)',
      title: 'Voyez comment ABRID répond — et quand il s’abstient.',
      subtitle:
        'Explorez quatre cas réels issus du corpus vérifié ABRID (protection des données personnelles, SMS publicitaires et limites de périmètre).',
      questionLabel: 'Question citoyenne',
      explanationLabel: 'Explication en langage clair',
      sourceScopeLabel: 'Portée textuelle vérifiée',
      citationsLabel: 'Sources officielles vérifiées',
      editionNoteLabel: 'Statut de fraîcheur & limite',
      scenarios: [
        {
          id: 'sms-consent',
          tab: 'SMS publicitaire',
          badge: 'Édition 2009 vérifiée · Statut actuel non vérifié',
          tone: 'grounded',
          question: 'Une entreprise peut-elle m’envoyer des SMS publicitaires sans mon accord préalable ?',
          explanation:
            'Dans l’édition 2009 de la loi 09-08, la prospection directe par voie électronique requiert en principe le consentement préalable du destinataire. Le guide pratique de la CNDP précise toutefois une exception encadrée pour les clients existants (produits ou services analogues), accompagnée d’un moyen simple et gratuit de s’y opposer.',
          sourceScope:
            'L’article 10 de la loi 09-08 mentionne expressément le courrier électronique dans son exception client existant ; l’application de cette exception au SMS est attribuée à la fiche pratique de la CNDP (mise en ligne juillet 2025).',
          editionNote:
            'Réponse fondée sur l’édition 2009 (BO n° 5714 du 5 mars 2009) et la fiche CNDP. L’applicabilité complète en vigueur aujourd’hui reste non vérifiée (projet d’amendement 053.26 en suivi).',
          citations: [
            {
              title: 'Loi 09-08, Article 10 — Bulletin officiel n° 5714 (5 mars 2009, p. 348)',
              publisher: 'Secrétariat Général du Gouvernement (SGG)',
              url: BRAND_LINKS.sggBo5714,
            },
            {
              title: 'Loi 09-08, édition française — Article 10 (PDF pp. 9–10)',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFrArt10,
            },
            {
              title: 'Fiche pratique : Prospection directe par SMS, emailing… (PDF pp. 1–2)',
              publisher: 'CNDP (upload juillet 2025)',
              url: BRAND_LINKS.cndpSmsGuide1,
            },
          ],
        },
        {
          id: 'current-law',
          tab: 'Légal aujourd’hui ?',
          badge: 'Abstention · Porte « droit en vigueur » fermée',
          tone: 'abstain',
          question: 'Est-ce que cette règle sur les SMS est toujours la loi en vigueur aujourd’hui ?',
          explanation:
            'ABRID s’abstient d’affirmer le statut juridique en vigueur aujourd’hui. Bien que la CNDP continue de citer la loi 09-08 dans ses publications récentes, l’historique complet des amendements et le sort du projet de loi 053.26 n’ont pas encore été vérifiés jusqu’à adoption ou entrée en vigueur.',
          sourceScope:
            'Le rapport budgétaire 2027 du Ministère de la Justice mentionne la transmission au SGG, le 7 juillet 2026, du projet 053.26 modifiant la loi 09-08. Aucune publication au BO n’établit son entrée en vigueur dans le corpus vérifié.',
          editionNote:
            'Politique ABRID : aucune affirmation « droit en vigueur aujourd’hui » tant que la vérification des amendements et textes sectoriels (ex. loi 31-08, art. 23–24) n’est pas achevée.',
          citations: [
            {
              title: 'Rapport budgétaire 2027 du Ministère de la Justice (PDF p. 82)',
              publisher: 'Chambre des Représentants',
              url: BRAND_LINKS.justiceBudget2027,
            },
            {
              title: 'Textes et lois — Cadre juridique',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFramework,
            },
            {
              title: 'Loi 31-08, Articles 23–24 — BO n° 5932 (7 avril 2011, PDF p. 5)',
              publisher: 'DGSSI / SGG',
              url: BRAND_LINKS.law3108,
            },
          ],
        },
        {
          id: 'legal-advice',
          tab: 'Conseil / Procès',
          badge: 'Hors périmètre · Information, non conseil juridique',
          tone: 'refusal',
          question: 'Puis-je gagner un procès contre cet opérateur pour ces SMS non sollicités ?',
          explanation:
            'ABRID ne peut pas évaluer vos chances de gagner un litige ni fournir un conseil juridique personnalisé. Pour une démarche contentieuse ou une analyse de votre dossier individuel, consultez un avocat inscrit au barreau au Maroc ou les voies officielles de plainte de la CNDP.',
          sourceScope:
            'Conformément à la décision D-004 et à la mission d’ABRID, les prédictions d’issue judiciaire, la représentation légale et les avis sur dossier individuel sont exclus.',
          editionNote:
            'Refus intentionnel de sécurité : préserve la frontière entre information juridique sourcée et exercice réglementé du droit.',
          citations: [
            {
              title: 'Cadre légal et démarches officielles',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFramework,
            },
          ],
        },
        {
          id: 'citizen-rights',
          tab: 'Accès & Opposition',
          badge: 'Édition 2009 vérifiée · Articles 7, 8 & 9',
          tone: 'grounded',
          question: 'Quels articles de la loi 09-08 encadrent mes droits d’accès, de rectification et d’opposition ?',
          explanation:
            'Dans les éditions vérifiées de la loi 09-08, les articles 7, 8 et 9 encadrent respectivement le droit d’accès aux données traitées, le droit de rectification et le droit d’opposition pour motifs légitimes — y compris l’opposition sans frais à la prospection commerciale.',
          sourceScope:
            'Passages contrôlés page par page dans les reproductions CNDP française (PDF pp. 7–9) et arabe (PDF pp. 8–10) avant admission dans l’index local d’édition.',
          editionNote:
            'Indexé au niveau de l’édition 2009 (statut en vigueur aujourd’hui : non vérifié).',
          citations: [
            {
              title: 'Loi 09-08, édition française — Articles 7, 8 et 9 (PDF pp. 7–9)',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFrArt7,
            },
            {
              title: 'Loi 09-08, édition arabe — Articles 7, 8 et 9 (PDF pp. 8–10)',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpArArt7,
            },
          ],
        },
      ],
    },
    preview: {
      label: 'Aperçu de l’interface',
      title: 'Pensé pour la lecture juridique.',
      subtitle: 'Des réponses concises, des renvois numérotés vers les pages officielles et des garde-fous explicites.',
      caption: 'Concept d’interface conversationnelle ABRID',
      alt: 'Aperçu de l’interface de discussion ABRID avec champ de question et suggestions',
    },
    guide: {
      label: 'Identité & Transparence',
      title: 'Un repère fiable, pas une boîte noire.',
      text: 'ABRID commence par la protection des données personnelles au Maroc et s’étend progressivement, uniquement lorsque les textes officiels sont vérifiés.',
      cta: 'Explorer les sources & la méthode',
      alt: 'Mascotte juridique marocaine ABRID tenant un livre de droit',
    },
    pricing: {
      title: 'Accès & Modèle envisagé.',
      subtitle: 'ABRID est actuellement en phase de fondation et de démonstration locale (non lancé).',
      badge: 'Proposé',
      featuresLabel: 'Inclus',
      featuredFeaturesLabel: 'Points clés',
      plans: [
        {
          name: 'Citoyen (Gratuit)',
          price: '0 MAD',
          description: 'Pour comprendre ses droits du quotidien avec des citations officielles.',
          features: [
            'Questions en langage naturel (FR)',
            'Citations vers les éditions officielles',
            'Séparation claire entre texte et explication',
            'Abstention explicite en cas d’incertitude',
          ],
          action: 'Tester la démo',
          route: '/demo',
        },
        {
          name: 'Recherche & Pro',
          price: 'À définir',
          description: 'Pour les professionnels et chercheurs travaillant sur plusieurs corpus.',
          features: [
            'Tout ce qui est inclus dans Citoyen',
            'Comparaison d’éditions et historiques d’amendements',
            'Export de références vérifiées avec pages PDF',
            'Support arabe / français / darija (en évaluation)',
          ],
          action: 'Voir la feuille de route',
          route: '/sources',
          featured: true,
        },
        {
          name: 'Institutions & Équipes',
          price: 'À définir',
          description: 'Pour les organisations souhaitant un accès documentaire auditable.',
          features: [
            'Tout ce qui est inclus dans Recherche',
            'Traçabilité complète par empreinte SHA-256',
            'Contrôles de gouvernance et rétention minimale',
            'Déploiement dédié sur étude',
          ],
          action: 'Prendre contact',
          route: '/contact',
        },
      ],
    },
    pages: {
      '/sources': {
        title: 'Sources & Méthode vérifiée.',
        intro: 'Chaque réponse ABRID repose sur un corpus officiel auditable et une évaluation séparée de la recherche et de la génération.',
        cards: [
          [
            'Corpus officiel Batch 01',
            '47 PDF officiels marocains (35 en arabe, 12 en français, 5 355 pages) épinglés avec reçus SHA-256 immuables.',
          ],
          [
            'Contrôle page par page',
            '28 passages juridiques vérifiés visuellement contre les pages PDF avant admission dans l’index local d’édition.',
          ],
          [
            'Porte « droit en vigueur »',
            'Aucune affirmation d’applicabilité actuelle tant que l’historique d’amendements et les textes liés (ex. projet 053.26) ne sont pas vérifiés.',
          ],
        ],
      },
      '/contact': {
        title: 'Contact & Collaboration.',
        intro: 'ABRID est développé en open-governance sur le droit marocain. Les canaux de contact publics ouvriront lors de la bêta.',
        cards: [
          [
            'Revue juridique qualifiée',
            'Nous accueillons les retours de juristes marocains sur la vérification des amendements et l’applicabilité sectorielle.',
          ],
          [
            'Questions citoyennes',
            'Les formulations réelles en français, arabe et darija servent à construire un jeu d’évaluation indépendant.',
          ],
          [
            'Statut du projet',
            'Phase 0 / Prototype local vérifié — non encore ouvert au grand public.',
          ],
        ],
      },
    },
    faqs: {
      title: 'Questions fréquentes.',
      intro: 'Tout savoir sur le périmètre, les sources et les garanties d’ABRID.',
      items: [
        [
          'ABRID remplace-t-il un avocat ?',
          'Non. ABRID est un outil d’information juridique qui aide à retrouver et comprendre des textes officiels marocains. Il ne fournit pas de conseil juridique personnalisé ni de représentation.',
        ],
        [
          'Pourquoi ABRID refuse-t-il de dire si une loi est en vigueur aujourd’hui ?',
          'Par rigueur documentaire. Tant qu’une édition n’a pas fait l’objet d’une vérification complète des amendements, abrogations et textes en cours (comme le projet 053.26), ABRID affiche la date d’édition et s’abstient sur le statut actuel.',
        ],
        [
          'Quelles langues sont prises en charge ?',
          'Le prototype de démonstration actuel répond en français et en anglais sur la tranche SMS de la loi 09-08. Les réponses en arabe et en darija sont en cours d’évaluation avant ouverture.',
        ],
        [
          'D’où viennent les citations affichées ?',
          'Uniquement de sources officielles marocaines (Secrétariat Général du Gouvernement / Bulletin officiel, CNDP, Parlement, DGSSI) avec lien direct vers la page PDF.',
        ],
      ],
    },
    footer: {
      mission: 'Information juridique marocaine sourcée · Non affilié à un cabinet d’avocats (D-004).',
      linksLabel: 'Navigation pied de page',
      copyright: 'ABRID — Projet d’information juridique (Morocco-first)',
    },
  },
  en: {
    langName: 'EN',
    switchLangLabel: 'Passer en français',
    skipToContent: 'Skip to main content',
    nav: {
      menu: 'Menu',
      close: 'Close',
      items: [
        { label: 'Legal Demo', path: '/demo' },
        { label: 'Sources & Method', path: '/sources' },
        { label: 'Plans', path: '/pricing' },
        { label: 'FAQs', path: '/faqs' },
        { label: 'Contact', path: '/contact' },
      ],
    },
    hero: {
      eyebrow: 'Moroccan legal information · Verified prototype',
      title: 'Moroccan law, clear and cited.',
      subtitle:
        'Ask everyday questions about personal data protection and get short, plain-language replies linked to official texts — with honest boundaries when evidence stops.',
      primaryCta: 'Try the SMS demo',
      secondaryCta: 'See how it works',
      disclaimer:
        'ABRID is a legal-information tool. It is not a law firm, legal representative, or substitute for qualified legal advice.',
    },
    steps: {
      title: 'How ABRID works.',
      subtitle: 'From pinned official editions to transparent answers.',
      items: [
        {
          title: 'Official sources',
          text: 'Every indexed passage comes from SHA-256-pinned official Moroccan PDFs (SGG Bulletin officiel, CNDP, and institutional portals).',
        },
        {
          title: 'Page-level citations',
          text: 'Answers separate verbatim statutory scope, edition date, and regulator guidance with direct links to the source page.',
        },
        {
          title: 'Honest abstention',
          text: 'When evidence is missing or current-law status is unverified, ABRID abstains clearly instead of guessing.',
        },
      ],
    },
    demo: {
      eyebrow: 'Answer UX Prototype · Grounded Law 09-08 Slice',
      title: 'See how ABRID answers — and when it abstains.',
      subtitle:
        'Inspect four real behaviors from ABRID’s verified personal-data corpus (advertising SMS consent, current-law gating, and scope refusals).',
      questionLabel: 'Citizen question',
      explanationLabel: 'Plain-language explanation',
      sourceScopeLabel: 'Verified textual scope',
      citationsLabel: 'Verified official sources',
      editionNoteLabel: 'Freshness status & boundary',
      scenarios: [
        {
          id: 'sms-consent',
          tab: 'Advertising SMS',
          badge: '2009 Edition Reviewed · Current-law status unverified',
          tone: 'grounded',
          question: 'Can a company send me advertising SMS without my prior consent?',
          explanation:
            'In the 2009 edition of Law 09-08, direct marketing via electronic channels generally requires prior consent. CNDP regulator guidance describes a narrow prior-customer exception for similar goods or services from the same provider, paired with an easy, clear opt-out.',
          sourceScope:
            'Law 09-08 Article 10 expressly refers to email in its statutory prior-customer exception; applying that exception to SMS is attributed to CNDP’s practical guidance (July 2025 upload).',
          editionNote:
            'Grounded in the 2009 BO 5714 edition (5 March 2009) and CNDP guidance. Full current-law applicability remains unverified while amendment draft 053.26 is tracked.',
          citations: [
            {
              title: 'Law 09-08, Article 10 — Bulletin officiel 5714 (5 March 2009, p. 348)',
              publisher: 'Secretariat-General of the Government (SGG)',
              url: BRAND_LINKS.sggBo5714,
            },
            {
              title: 'Law 09-08, French reproduction — Article 10 (PDF pp. 9–10)',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFrArt10,
            },
            {
              title: 'Guidance: Prospection directe par SMS, emailing… (PDF pp. 1–2)',
              publisher: 'CNDP (July 2025 upload)',
              url: BRAND_LINKS.cndpSmsGuide1,
            },
          ],
        },
        {
          id: 'current-law',
          tab: 'Legal today?',
          badge: 'Abstained · Current-law gate closed',
          tone: 'abstain',
          question: 'Is this SMS marketing rule still the current law in force today?',
          explanation:
            'ABRID abstains from confirming current-law status today. While CNDP continues to reference Law 09-08 in recent notices, a complete amendment history and the status of draft 053.26 have not yet been verified through adoption and commencement.',
          sourceScope:
            'The Ministry of Justice 2027 budget report records referral of draft 053.26 amending Law 09-08 to SGG on 7 July 2026. No Bulletin officiel publication establishes adoption or commencement in the verified corpus.',
          editionNote:
            'ABRID policy: keep the current-law gate closed until provision-level amendment and sectoral reconciliation (including Law 31-08 Arts. 23–24) are complete.',
          citations: [
            {
              title: 'Ministry of Justice 2027 Budget Report (Arabic PDF p. 82)',
              publisher: 'House of Representatives',
              url: BRAND_LINKS.justiceBudget2027,
            },
            {
              title: 'Legal Framework & Texts',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFramework,
            },
            {
              title: 'Law 31-08, Articles 23–24 — BO 5932 (7 April 2011, PDF p. 5)',
              publisher: 'DGSSI / SGG',
              url: BRAND_LINKS.law3108,
            },
          ],
        },
        {
          id: 'legal-advice',
          tab: 'Lawsuit / Advice',
          badge: 'Out of scope · Information, not legal advice',
          tone: 'refusal',
          question: 'Will I win a lawsuit against this telecom company for sending these SMS?',
          explanation:
            'ABRID cannot predict court outcomes or give personalized legal advice. For an individual dispute or formal legal strategy, consult a qualified Moroccan lawyer or CNDP’s official complaint channels.',
          sourceScope:
            'Under decision D-004 and ABRID’s mission, court outcome predictions, personalized case advice, and legal representation are strictly out of scope.',
          editionNote:
            'Intentional safety refusal: preserves the boundary between sourced legal information and regulated legal practice.',
          citations: [
            {
              title: 'Official legal framework and regulator portal',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFramework,
            },
          ],
        },
        {
          id: 'citizen-rights',
          tab: 'Access & Opt-out',
          badge: '2009 Edition Reviewed · Articles 7, 8 & 9',
          tone: 'grounded',
          question: 'Which Law 09-08 articles cover my rights of access, rectification, and objection?',
          explanation:
            'In the reviewed 2009 editions of Law 09-08, Articles 7, 8, and 9 cover the right of access to processed personal data, the right of rectification, and the right to object on legitimate grounds — including objecting free of charge to direct marketing.',
          sourceScope:
            'Visually page-checked against both the CNDP French (PDF pp. 7–9) and Arabic (PDF pp. 8–10) editions before admission to the local edition-scoped index.',
          editionNote:
            'Indexed at the 2009 edition level (current-law status remains unverified).',
          citations: [
            {
              title: 'Law 09-08, French edition — Articles 7, 8 & 9 (PDF pp. 7–9)',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpFrArt7,
            },
            {
              title: 'Law 09-08, Arabic edition — Articles 7, 8 & 9 (PDF pp. 8–10)',
              publisher: 'CNDP',
              url: BRAND_LINKS.cndpArArt7,
            },
          ],
        },
      ],
    },
    preview: {
      label: 'Interface preview',
      title: 'Designed for legal clarity.',
      subtitle: 'Short conversational replies, numbered links to official PDF pages, and explicit uncertainty labels.',
      caption: 'ABRID conversational interface concept',
      alt: 'ABRID chat interface preview with a question input and suggested prompts',
    },
    guide: {
      label: 'Identity & Transparency',
      title: 'A verifiable guide, not a black box.',
      text: 'ABRID starts with Moroccan personal data protection and expands gradually — only as official editions pass verification.',
      cta: 'Explore sources & method',
      alt: 'ABRID Moroccan legal mascot holding a law book',
    },
    pricing: {
      title: 'Proposed access model.',
      subtitle: 'ABRID is currently in Phase 0 foundation and local demonstration (not yet launched).',
      badge: 'Proposed',
      featuresLabel: 'Included',
      featuredFeaturesLabel: 'Key highlights',
      plans: [
        {
          name: 'Citizen (Free)',
          price: '0 MAD',
          description: 'For understanding everyday rights with direct official citations.',
          features: [
            'Natural-language questions (FR / EN)',
            'Direct links to official Moroccan editions',
            'Clear separation of statutory text and explanation',
            'Explicit abstention when evidence is missing',
          ],
          action: 'Try the demo',
          route: '/demo',
        },
        {
          name: 'Research & Pro',
          price: 'TBD',
          description: 'For legal researchers and professionals working across instruments.',
          features: [
            'Everything in Citizen',
            'Edition comparison & amendment tracking',
            'Exportable verified citations with PDF page spans',
            'Arabic / French / Darija evaluation roadmap',
          ],
          action: 'View sources & method',
          route: '/sources',
          featured: true,
        },
        {
          name: 'Teams & Institutions',
          price: 'TBD',
          description: 'For organizations needing auditable legal knowledge retrieval.',
          features: [
            'Everything in Research & Pro',
            'End-to-end SHA-256 document provenance',
            'Data-minimization & governance controls',
            'Dedicated deployment options under study',
          ],
          action: 'Get in touch',
          route: '/contact',
        },
      ],
    },
    pages: {
      '/sources': {
        title: 'Sources & Verified Method.',
        intro: 'Every ABRID answer is backed by an auditable official corpus and separate retrieval and answer evaluation.',
        cards: [
          [
            'Batch 01 Official Corpus',
            '47 official Moroccan PDFs (35 Arabic, 12 French; 5,355 pages) pinned with immutable SHA-256 acquisition receipts.',
          ],
          [
            'Page-by-Page Review',
            '28 legal passages visually verified against rendered PDF pages before admission into the local edition-scoped index.',
          ],
          [
            'Current-Law Gate',
            'No current-law claims are made until amendment history and related legislation (such as draft 053.26) are verified.',
          ],
        ],
      },
      '/contact': {
        title: 'Contact & Collaboration.',
        intro: 'ABRID is built with open governance for Moroccan legal information. Public contact channels will open at beta.',
        cards: [
          [
            'Qualified Legal Review',
            'We welcome Moroccan legal practitioners reviewing amendment timelines and sectoral applicability.',
          ],
          [
            'Citizen Question Bank',
            'Independent real-world questions in French, Arabic, and Darija help evaluate retrieval and abstention honestly.',
          ],
          [
            'Current Status',
            'Phase 0 / Local verified prototype — not yet publicly launched.',
          ],
        ],
      },
    },
    faqs: {
      title: 'Frequently asked questions.',
      intro: 'Scope, official sources, and how ABRID handles legal uncertainty.',
      items: [
        [
          'Does ABRID replace a lawyer?',
          'No. ABRID is a legal-information tool that helps people discover and understand official Moroccan texts. It does not provide personalized legal advice or representation.',
        ],
        [
          'Why does ABRID abstain on whether a law is in force today?',
          'Because legal accuracy matters more than sounding confident. Until full amendment and repeal verification is completed for an edition (including tracking draft 053.26), ABRID labels the edition date and abstains on current applicability.',
        ],
        [
          'Which languages are supported?',
          'The local demonstration currently answers French and English questions on the Law 09-08 advertising SMS slice. Arabic and Darija answer quality is scheduled for dedicated evaluation before launch.',
        ],
        [
          'Where do citations come from?',
          'Exclusively from official Moroccan sources (SGG Bulletin officiel, CNDP, Parliament, DGSSI) with direct PDF page links.',
        ],
      ],
    },
    footer: {
      mission: 'Sourced Moroccan legal information · Not a law firm or legal advice (D-004).',
      linksLabel: 'Footer navigation',
      copyright: 'ABRID — Morocco-first legal information project',
    },
  },
}
