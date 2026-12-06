"""Everything the profile art says. Edit this file, then run:  python tools/build_assets.py

Both editions (Halo for dark mode, Skyrim for light mode) are drawn from these lists,
so a change here lands in both.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GITHUB_USER = "Vhutali01"

NAME = "VHUTALI TSANWANI"


SUBTITLE = "MSc COMPUTER SCIENCE  ·  MACHINE LEARNING  ·  CAPE TOWN"


OBJECTIVE = "MSc research in machine learning"


PORTRAIT = ROOT / "WhatsApp Image 2026-04-14 at 18.10.35.2.jpeg"  # set to None for an emblem


TRANSMISSIONS = [
    "Building machine learning that helps clinicians triage children's oral health.",
    "MSc Computer Science @ University of the Western Cape.",
    "Graduate Lecturing Assistant: data structures & algorithms for 240+ students.",
    "Curiosity freed the cat.",
]


DOSSIER_FIELDS = [
    ("DESIGNATION", "VHUTALI TSANWANI"),
    ("CLASS", "MSc COMPUTER SCIENCE"),
    ("STATION", "UNIVERSITY OF THE WESTERN CAPE"),
    ("LOCATION", "CAPE TOWN, SOUTH AFRICA  ·  UTC+2"),
    ("SPECIALISATION", "MACHINE LEARNING  ·  STATISTICAL MODELLING"),
    ("ASSIGNMENT", "GRADUATE LECTURING ASSISTANT  ·  CSC211/212"),
    ("PREVIOUS POSTINGS", "NITheCS RESEARCH INTERN  ·  SHOPRITE ML"),
    ("STATUS", "ACTIVE  ·  OPEN TO RESEARCH COLLABORATION"),
]


DOSSIER_READOUTS = [
    ("83.75%", "HONOURS AVERAGE"),
    ("240+", "STUDENTS FACILITATED"),
    ("SATNAC 25", "CONFERENCE SPEAKER"),
    ("2022", "AT UWC SINCE"),
]


# kind/title/text/reward/stack feed the Skyrim quest cards; op is the Halo mission name.
QUESTS = [
    dict(slug="oralsmart", op="OP. ORALSMART", kind="MAIN QUEST", status="done", title="The OralSmart Referral",
         text="An ML referral system for children aged 0 to 6 in South Africa. A scikit-learn MLP "
              "classifies risk with criteria checked by clinicians, served through a Django + MySQL platform.",
         reward="Presented at SATNAC 2025", stack="PYTHON · SCIKIT-LEARN · DJANGO · MYSQL"),
    dict(slug="masters", op="OP. MASTER'S PATH", kind="MAIN QUEST", status="active", title="The Master's Path",
         text="MSc research at UWC on machine learning for oral health, including a systematic review "
              "of ML model classes for dental caries detection.",
         reward="A thesis, and new knowledge", stack="MACHINE LEARNING · SYSTEMATIC REVIEW"),
    dict(slug="dental-forge", op="OP. SYNTHETIC TEETH", kind="SIDE QUEST", status="active", title="Forging Synthetic Teeth",
         text="Generating realistic synthetic dental data four ways: rule-based generation, diffusion "
              "models, GANs and statistical copulas.",
         reward="Data where real data is scarce", stack="PYTHON · GANS · DIFFUSION · COPULAS"),
    dict(slug="greenguard", op="OP. GREENGUARD", kind="SIDE QUEST", status="active", title="GreenGuard",
         text="An IoT greenhouse monitoring dashboard that sends SMS and WhatsApp alerts, with a "
              "plain-language guide written for non-technical farmers.",
         reward="MICT SETA Hackathon", stack="IOT · DASHBOARDS · MESSAGING"),
    dict(slug="pavelpayments", op="OP. PAVELPAYMENTS", kind="SIDE QUEST", status="done", title="PavelPayments",
         text="Usage-based micropayments on Interledger Open Payments: pay-per-minute gym sessions and "
              "video paid by the second through Web Monetization.",
         reward="Hackathon build", stack="TYPESCRIPT · OPEN PAYMENTS · WEB MONETIZATION"),
    dict(slug="nithecs", op="OP. THOHOYANDOU", kind="SIDE QUEST", status="done", title="The Thohoyandou Internship",
         text="Research internship at the National Institute for Theoretical and Computational "
              "Sciences: a supervised predictive-modelling project on public-health data.",
         reward="NITheCS, Jun to Jul 2025", stack="PREDICTIVE MODELLING · PUBLIC HEALTH"),
]


PUBLICATIONS = [
    dict(slug="jbi-protocol", tag="SYSTEMATIC REVIEW PROTOCOL", state="IN PREPARATION · 2026",
         title="Comparison of Diagnostic Accuracy and the Trends in Machine-Learning Model Classes "
               "for Dental Caries Detection: A Systematic Review Protocol",
         authors="V. Tsanwani, O. E. Isafiade, R. C. Kotze, N. Layloo",
         venue="University of the Western Cape"),
    # TODO: replace with the exact paper title, co-authors and DOI/link.
    dict(slug="satnac-2025", tag="CONFERENCE PAPER & TALK", state="PRESENTED · 2025",
         title="OralSmart: Machine-Learning Risk Classification and Referral for Children's Oral Health",
         authors="V. Tsanwani et al.",
         todo=True,
         venue="Southern Africa Telecommunication Networks and Applications Conference (SATNAC 2025)"),
]


CONSTELLATIONS = [
    dict(name="MACHINE LEARNING", rank="RESEARCH  ·  SATNAC 2025", shape="net",
         perks="scikit-learn · MLPs · neural networks · predictive modelling · GANs & diffusion"),
    dict(name="PYTHON", rank="3+ YEARS", shape="serpent",
         perks="Django · Jupyter · pandas · NumPy · scikit-learn"),
    dict(name="JAVA", rank="3+ YEARS  ·  TEACHES IT", shape="cup",
         perks="OOP · data structures · algorithms · CSC211/212"),
    dict(name="STATISTICS", rank="2+ YEARS", shape="bell",
         perks="R · SAS · mathematical statistics · statistical modelling"),
    dict(name="DATA & WEB", rank="1+ YEAR", shape="vault",
         perks="SQL · MySQL · Django · TypeScript · HTML/CSS"),
]


MEDALS = [
    dict(value="SATNAC 25", label="CONFERENCE SPEAKER", sub="OralSmart research", icon="mic", hue="gold"),
    dict(value="83.75%", label="HONOURS AVERAGE", sub="BSc (Hons) CS, 2025", icon="laurel", hue="cyan"),
    dict(value="240+", label="STUDENTS FACILITATED", sub="per session, DSA", icon="group", hue="violet"),
    dict(value="TUTOR LEAD", label="TEAM COORDINATOR", sub="CSC211 / CSC212", icon="chevrons", hue="green"),
    dict(value="2X", label="HACKATHON BUILDS", sub="PavelPayments, GreenGuard", icon="bolt", hue="red"),
    dict(value="NITheCS", label="RESEARCH INTERN", sub="Thohoyandou, 2025", icon="atom", hue="blue"),
]


# Section headers, in README order: (key, Halo title, Halo code line, Skyrim title, Skyrim subtitle)
SECTIONS = [
    ("profile", "SPARTAN DOSSIER", "SEC 01  //  PERSONNEL FILE", "CHARACTER SHEET", "Who walks these roads"),
    ("quests", "MISSION LOG", "SEC 02  //  OPERATIONS", "QUEST LOG", "Deeds in progress, and deeds done"),
    ("honours", "COMMENDATIONS", "SEC 03  //  FIELD HONOURS", "DEEDS & HONOURS", "Glory earned along the way"),
    ("pubs", "INTEL ARCHIVE", "SEC 04  //  PUBLICATIONS", "SCROLLS OF KNOWLEDGE", "Publications, papers and talks"),
    ("armory", "ARMORY", "SEC 05  //  TOOLS OF THE TRADE", "THE ARMOURY", "Tools of the trade"),
    ("skills", "TACTICAL LOADOUT", "SEC 06  //  SKILL MATRIX", "SKILL CONSTELLATIONS", "Read the stars to know the warrior"),
    ("stats", "SERVICE RECORD", "SEC 07  //  COMBAT TELEMETRY", "THE CHRONICLE", "Every step of the journey, recorded"),
    ("dragon", "CONTAINMENT BREACH", "SEC 08  //  SOMETHING IS EATING MY COMMITS", "THE DRAGON'S HOARD", "It feeds on every commit"),
    ("comms", "OPEN CHANNEL", "SEC 09  //  COMMS ARRAY", "SEND A COURIER", "Letters reach me swiftly"),
]

# Skyrim character sheet (the Halo dossier uses DOSSIER_FIELDS above)
SHEET_FIELDS = [
    ("CLASS", "Scholar of Computer Science (MSc)"),
    ("HOLD", "University of the Western Cape"),
    ("HOMELAND", "Cape Town, South Africa"),
    ("DISCIPLINE", "Machine Learning & Statistical Modelling"),
    ("GUILD RANK", "Graduate Lecturing Assistant, CSC211/212"),
    ("PAST QUESTS", "NITheCS research intern · Shoprite ML"),
    ("SEEKING", "Fellow adventurers for research"),
]

HINT_HALO = "SEEING THE RING?  SWITCH GITHUB TO LIGHT MODE TO ENTER SKYRIM"
HINT_SKYRIM = "Seeing Skyrim? Switch GitHub to dark mode to board the Ring."
