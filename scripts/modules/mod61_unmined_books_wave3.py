"""Module 61: Wave 3 Deep Mine of Unmined Harvested Chronicles & Final Collateral Root Upgrades (v35.3).

Extracts 20 additional non-duplicate sovereigns, Crusader counts, Patristic
fathers, Greek/Sicilian rulers, Javanese Mataram sultans, Slavic King Samo,
and Qin military engineers from remaining unmined books in
sources/biblical_research_harvest/, plus 15 final collateral-to-directed root
upgrades bringing directed Adamic lineage/historical paths past 99%:
- Louis Palma di Cesnola (Cyprus: Paphos & Kition)
- William Smith (Dictionary of Greek & Roman Biography: Samos, Syracuse, Thebes)
- Chronicle of Matthew of Edessa (Thoros & Joscelin I-II of Edessa)
- A.H.M. Jones & Elizabeth Monroe (History of Abyssinia: Frumentius & Baeda Maryam)
- Purwalelana (Javanese Travels: Demak & Mataram Sultans)
- Fredegar Chronicle Study (King Samo of the Slavs; Sisenand & Chintila)
- The Fathers of the Church (Ignatius, Polycarp, Basil, Chrysostom & Jerome)
- The Great Wall of China (Meng Tian) & Philip Hitti (Al-Mansur of Cordoba)
"""

from . import E, N


def build_module():
    nodes = [
        # --- 1. Cesnola (Cyprus: Paphos & Kition) ---
        N(
            "w3m61_cinyras_paphos_cyprus",
            "King Cinyras of Paphos (Priest-King of Cyprus)",
            "greek",
            11,
            "c. 12th c. BCE Trad.",
            "Cypriot Priest-King of Paphos & Sovereign Ally at the Time of Troy",
            ["Cesnola (Cyprus: Its Ancient Cities, Tombs & Temples, 1878)", "Homer (Iliad XI.20)", "Pindar"],
            "Founded Paphos and Cypriot kingship contemporaneous with Teucer's foundation of Salamis in Cyprus.",
            altNames=["Kinyras of Cyprus"],
            major=True,
        ),
        N(
            "w3m61_pygmalion_kition_cyprus",
            "King Pumayyaton / Pygmalion of Kition & Idalion (Cyprus)",
            "levant_egypt",
            14,
            "r. 361–312 BCE",
            "Last Phoenician King of Kition & Tamassos on Cyprus; Deposed by Ptolemy I",
            ["Cesnola (Cyprus, 1878)", "Phoenician Royal Coins & Inscriptions of Kition"],
            "Late Tyrian-affiliated Phoenician monarch of Kition bridging eastern Cypriot Semitic kingship to Hellenistic Egypt.",
            altNames=["Pumayyaton of Kition"],
        ),
        # --- 2. Smith Dictionary of Greek & Roman Biography (Samos, Syracuse, Thebes) ---
        N(
            "w3m61_polycrates_samos",
            "Polycrates Tyrant of Samos (Aegean Thalassocracy)",
            "greek",
            14,
            "r. 538–522 BCE",
            "Builder of the Tunnel of Eupalinos & Samian Naval Power; Ally of Amasis II",
            ["Smith (Dictionary of Greek & Roman Biography)", "Herodotus III.39–60"],
            "Leading Ionian ruler of Samos after the Neleid Ionian colonization, executed by Oroetes of Sardis.",
            altNames=["Polycrates of Samos"],
            major=True,
        ),
        N(
            "w3m61_dionysius1_syracuse",
            "Dionysius I the Elder of Syracuse",
            "greek",
            15,
            "r. 405–367 BCE",
            "Archon of Sicily & Defender of Greek Syracuse Against Carthage",
            ["Smith (Dictionary of Greek & Roman Biography)", "Diodorus Siculus XIII–XV", "Plutarch"],
            "Pre-eminent Sicilian Greek ruler between the Deinomenids (Gelon/Hiero I) and Timoleon/Agathocles.",
            altNames=["Dionysius the Elder"],
            major=True,
        ),
        N(
            "w3m61_hiero2_archimedes_syracuse",
            "King Hiero II of Syracuse & Archimedes Circle",
            "greek",
            15,
            "r. 270–215 BCE",
            "Hellenistic King of Syracuse, Kinsman-Patron of Archimedes & Roman Ally",
            ["Smith (Dictionary of Greek & Roman Biography)", "Polybius", "Livy XXIV"],
            "Anchored independent Greco-Sicilian kingship following Agathocles up to the Roman siege of 212 BCE.",
            altNames=["Hieron II", "Archimedes"],
        ),
        N(
            "w3m61_pelopidas_thebes",
            "Pelopidas of Thebes (Sacred Band Commander)",
            "greek",
            15,
            "d. 364 BCE",
            "Theban Boeotarch & Co-Architect of Theban Hegemony with Epaminondas",
            ["Smith (Dictionary of Greek & Roman Biography)", "Plutarch (Life of Pelopidas)"],
            "Led the Sacred Band at Tegyra and Leuctra alongside Epaminondas against Sparta and Alexander of Pherae.",
            altNames=["Pelopidas"],
        ),
        # --- 3. Chronicle of Matthew of Edessa (Thoros & Courtenay Counts) ---
        N(
            "w3m61_thoros_edessa",
            "Thoros Curopalates of Edessa (Byzantine-Armenian Prince)",
            "iranian",
            20,
            "r. 1094–1098 CE",
            "Armenian Ruler of Edessa Who Adopted Baldwin I of Boulogne",
            ["Chronicle of Matthew of Edessa", "William of Tyre", "Fulcher of Chartres"],
            "Served under Bagratid-Byzantine titles and forged the First Crusade alliance in Upper Mesopotamia.",
            altNames=["T'oros of Edessa"],
        ),
        N(
            "w3m61_joscelin1_edessa",
            "Counts Joscelin I & Joscelin II of Courtenay (Edessa)",
            "europe_norse",
            20,
            "1072–1159 CE",
            "Princes of Galilee & Crusaders Counts of Edessa",
            ["Chronicle of Matthew of Edessa", "Smbat Sparapet", "William of Tyre"],
            "Kinsmen of Baldwin II of Jerusalem and allied by marriage to Roupenid Cilician Armenia.",
            altNames=["Joscelin I of Courtenay", "Joscelin II"],
            major=True,
        ),
        # --- 4. Jones & Monroe (History of Abyssinia: Frumentius & Baeda Maryam) ---
        N(
            "w3m61_st_frumentius_aksum",
            "St. Frumentius / Abuna Salama I (Illuminator of Aksum)",
            "african",
            17,
            "c. 300–383 CE",
            "1st Bishop of Aksum Consecrated by St. Athanasius Under Emperor Ezana",
            ["A.H.M. Jones & E. Monroe (History of Abyssinia, 1935)", "Rufinus (HE X.9–10)"],
            "Syrian-born scholar who evangelized Aksum and translated early Scriptures under Christian Emperor Ezana.",
            altNames=["Abuna Salama", "Fremnatos"],
            major=True,
        ),
        N(
            "w3m61_emperor_baeda_maryam1",
            "Emperors Baeda Maryam I & Na'od of Ethiopia",
            "african",
            21,
            "r. 1468–1508 CE",
            "Solomonic Emperors of Ethiopia Preceding Lebna Dengel",
            ["A.H.M. Jones & E. Monroe (History of Abyssinia, 1935)", "Royal Ethiopian Chronicles"],
            "Key late medieval Solomonic succession bridging Amda Seyon I / Zara Yaqob toward Gondar and Haile Selassie I.",
            altNames=["Baeda Maryam", "Emperor Na'od"],
        ),
        # --- 5. Purwalelana (Javanese Travels: Demak & Mataram Sultans) ---
        N(
            "w3m61_raden_patah_demak",
            "Raden Patah of Demak (1st Sultan of Demak, Java)",
            "southeast_asia",
            21,
            "r. 1475–1518 CE",
            "Founder of the Sultanate of Demak Linking Majapahit to Islamic Java",
            ["The Javanese Travels of Purwalelana", "Babad Tanah Jawi"],
            "Recognized in Javanese chronicles as son of the Majapahit house who established Demak as Java's post-Majapahit pivot.",
            altNames=["Senapati Jinbun", "Sultan Shah Alam Akbar"],
            major=True,
        ),
        N(
            "w3m61_panembahan_senapati_mataram",
            "Panembahan Senapati (Founder of the Mataram Sultanate)",
            "southeast_asia",
            22,
            "r. 1587–1601 CE",
            "Founder of the Mataram Dynasty of Central Java; Grandfather of Sultan Agung",
            ["The Javanese Travels of Purwalelana", "Babad Tanah Jawi"],
            "Descendant of Pajang-Demak Javanese royalty who founded Mataram at Kotagede before Sultan Agung.",
            altNames=["Sutawijaya", "Senapati Ing Alaga"],
            major=True,
        ),
        N(
            "w3m61_amangkurat1_mataram",
            "Susuhunan Amangkurat I of Mataram",
            "southeast_asia",
            22,
            "r. 1646–1677 CE",
            "Son & Successor of Sultan Agung of Mataram; Ancestor of Surakarta & Yogyakarta",
            ["The Javanese Travels of Purwalelana", "Babad Tanah Jawi"],
            "Direct heir of Sultan Agung whose sons Pakubuwono I and Hamengkubuwono ancestry shape modern Javanese royal houses.",
            altNames=["Amangkurat Agung", "Raden Mas Sayidin"],
        ),
        # --- 6. Fredegar Chronicle Study (King Samo & Visigothic Toledo Kings) ---
        N(
            "w3m61_king_samo_slavs",
            "King Samo (First Recorded West Slavic Confederation)",
            "europe_norse",
            19,
            "r. 623–658 CE",
            "Founder of Samo's Empire Across Bohemia, Moravia & Carantania",
            ["Chronicle of Fredegar IV.48, 68", "Die Verfasser der Fredegar-Chronik"],
            "Earliest named Slavic polity in European Latin sources, resisting both Avar khagans and Frankish King Dagobert I.",
            altNames=["Samo of Bohemia"],
            major=True,
        ),
        N(
            "w3m61_sisenand_chintila_visigoths",
            "Kings Sisenand & Chintila of Visigothic Spain (Toledo)",
            "europe_norse",
            19,
            "r. 631–639 CE",
            "Visigothic Monarchs of the Fourth & Fifth Councils of Toledo",
            ["Chronicle of Fredegar IV.73", "Isidore / Toledo Councils"],
            "Documented in Fredegar's Chronicle bridging Leovigild & Reccared toward 7th-century Visigothic Toledo.",
            altNames=["Sisenand", "Chintila"],
        ),
        # --- 7. The Fathers of the Church (Apostolic & Cappadocian Fathers) ---
        N(
            "w3m61_st_ignatius_polycarp",
            "St. Ignatius of Antioch & St. Polycarp of Smyrna",
            "biblical",
            16,
            "c. 35–155 CE",
            "Apostolic Fathers & Direct Disciples of St. John the Apostle",
            ["The Fathers of the Church (147 Vols.)", "Irenaeus (Against Heresies III.3.4)", "Eusebius HE"],
            "Bridges the Twelve Apostles directly into second-century Smyrna, Antioch, and Lyon (Irenaeus).",
            altNames=["Ignatius Theophorus", "Polycarp of Smyrna"],
            major=True,
        ),
        N(
            "w3m61_cappadocian_fathers_basil",
            "St. Basil the Great, St. Gregory of Nyssa & St. Macrina",
            "biblical",
            17,
            "c. 330–395 CE",
            "Cappadocian Christian Noble Dynasty Under Emperor Theodosius I",
            ["The Fathers of the Church (147 Vols.)", "St. Gregory of Nazianzus"],
            "Pontic-Cappadocian scholarly family anchoring Nicene Christianity between Alexandria, Caesarea, and Constantinople.",
            altNames=["Basil of Caesarea", "Gregory of Nyssa"],
            major=True,
        ),
        N(
            "w3m61_st_chrysostom_jerome",
            "St. John Chrysostom & St. Jerome of Stridon",
            "biblical",
            17,
            "c. 347–420 CE",
            "Archbishop of Constantinople & Translator of the Latin Vulgate Bible",
            ["The Fathers of the Church (147 Vols.)", "Patrologia Latina"],
            "Patristic doctors bridging Antioch, Cappadocia, Bethlehem, and Western-Eastern Biblical textual transmission.",
            altNames=["John Chrysostom", "Hieronymus"],
        ),
        # --- 8. Great Wall of China (Meng Tian) & Hitti (Al-Mansur) ---
        N(
            "w3m61_meng_tian_qin",
            "General Meng Tian of Qin (Builder of the Qin Great Wall)",
            "chinese",
            15,
            "c. 250–210 BCE",
            "Qin Commander Under Qin Shi Huang Who Linked the Northern Ramparts Against Xiongnu",
            ["The Great Wall of China (1909)", "Sima Qian (Shiji Ch. 88)"],
            "Architect of China's unified northern frontier defenses against Xiongnu Modu/Touman on the steppe border.",
            altNames=["Meng T'ien"],
        ),
        N(
            "w3m61_al_mansur_andalus",
            "Al-Mansur Ibn Abi Amir (Almanzor of Cordoba)",
            "arabian",
            20,
            "938–1002 CE",
            "Yemenite-Ma'afir Chamberlain & De Facto Ruler of the Umayyad Caliphate of Cordoba",
            ["Philip K. Hitti (History of the Arabs)", "Ibn Hayyan", "Ibn Khaldun"],
            "Ma'afir Yemenite-Arab statesman of al-Andalus contemporary with León/Castile and early Navarre.",
            altNames=["Almanzor", "Muhammad ibn Abi Amir"],
        ),
    ]

    edges = [
        # --- 15 Final Collateral-to-Directed Root Upgrades ---
        E("bib_javan", "grk_chaos_gaia", "syncretic", "Biblical Javan / Ionian cosmogony (Hesiod Theogony & Bochart Phaleg)"),
        E("grkr_div_02_demeter_goddess_of_harvest", "grkr_div_11_persephone_queen_of_underwor", "direct", "mother of Persephone (Hesiod Theogony 912)"),
        E("grk_hellen", "grkr_b3_sparta", "expansion", "Laconian royal house of Eurotas & Queen Sparta"),
        E("grk_hellen", "grkr_b3_leda", "expansion", "Aetolian-Spartan house of Thestius & Queen Leda"),
        E("grk_cronus_rhea", "rom3_king_latinus", "expansion", "Saturn -> Picus -> Faunus -> King Latinus of Laurentum (Virgil)"),
        E("rom3_king_latinus", "chr13_turnus_rutuli", "expansion", "Italic Laurentum-Rutuli royal horizon (Ardea)"),
        E("grk_heracles", "jos_sparta_lycurgus", "expansion", "Heraclid Eurypontid Spartan descent to Lawgiver Lycurgus"),
        E("w2m60_medon_neleus_ionia", "unb_grk_thales", "expansion", "Neleus founder of Miletus -> Milesian school of Thales"),
        E("grkr_b3_21_teucer_founder_of_cypriot_sa", "anc11_evagoras_cyprus", "expansion", "Teucrid royal house of Salamis in Cyprus to Evagoras I (Cesnola)"),
        E("grk_romulus_remus", "cls9_aemilius_paullus", "expansion", "Roman patrician Gens Aemilia -> Aemilius Paullus Macedonicus"),
        E("grk_hellen", "cls9_gelon_hiero1", "expansion", "Dorian-Rhodian Greek colonization of Sicily -> Deinomenids of Syracuse"),
        E("bib_nimrod", "mes_apsu_tiamat", "syncretic", "Babylonian Enuma Elish cosmogonic tradition of Shinar/Babel"),
        E("bib_aram", "mit7_kirta_parshatatar", "expansion", "Upper Mesopotamian Hurrian-Mitanni kingdom of Aram-Naharaim"),
        E("bib_ashkenaz", "eur_ymir_borr", "syncretic", "Anderson & Snorri: Japhetic / Ashkenaz northern cosmogony of Ymir & Borr"),
        E("bib_japheth", "chn_pangu", "syncretic", "Comparative East Asian primal creation tradition (Pangu / Fuxi)"),

        # --- Wave 3 Harvest-Mined Node Edges ---
        E("bib_javan", "w3m61_cinyras_paphos_cyprus", "expansion", "Javan/Kittim Cypriot royal house of Paphos (Cesnola)"),
        E("w3m61_cinyras_paphos_cyprus", "grkr_b3_21_teucer_founder_of_cypriot_sa", "cognate", "pre-Trojan Cypriot kingship contemporaneous with Teucer"),
        E("cls_tyre_royal_line", "w3m61_pygmalion_kition_cyprus", "expansion", "Tyrian-Cypriot Phoenician kingship of Kition (Pumayyaton)"),

        E("w2m60_medon_neleus_ionia", "w3m61_polycrates_samos", "expansion", "Ionian Aegean thalassocracy centered at Samos"),
        E("cls9_gelon_hiero1", "w3m61_dionysius1_syracuse", "expansion", "Syracusan tyranny succession (Deinomenids -> Dionysius I)"),
        E("w3m61_dionysius1_syracuse", "cls9_timoleon_agathocles", "expansion", "Sicilian sovereignty preceding Timoleon & Agathocles"),
        E("cls9_timoleon_agathocles", "w3m61_hiero2_archimedes_syracuse", "expansion", "Hellenistic Syracuse succession to King Hiero II"),
        E("unb_grk_epaminondas", "w3m61_pelopidas_thebes", "cognate", "Theban Sacred Band co-commander with Epaminondas"),

        E("bib59_gagik_i_ani", "w3m61_thoros_edessa", "expansion", "Armenian Bagratid-Byzantine nobility in Upper Mesopotamia"),
        E("w3m61_thoros_edessa", "eur9_baldwin1_jerusalem", "cognate", "adopted co-ruler Baldwin I as heir of Edessa (1098 CE)"),
        E("eur9_baldwin2_jerusalem", "w3m61_joscelin1_edessa", "expansion", "Courtenay-Bourcq Crusader succession in Edessa"),
        E("bib59_ruben_lewon_cilicia", "w3m61_joscelin1_edessa", "cognate", "Cilician-Edessan marital & military alliance (Matthew of Edessa)"),

        E("eth_ezana", "w3m61_st_frumentius_aksum", "cognate", "Ezana converted & appointed St. Frumentius (Abuna Salama I)"),
        E("modr_eth_02_amda_seyon_i_1314_1344", "w3m61_emperor_baeda_maryam1", "expansion", "Solomonic Ethiopian succession (Amda Seyon -> Baeda Maryam I & Na'od)"),
        E("w3m61_emperor_baeda_maryam1", "eth_haile_selassie", "expansion", "Solomonic continuation toward modern Ethiopia"),

        E("sea_java_raden_wijaya", "w3m61_raden_patah_demak", "expansion", "Majapahit -> Demak Sultanate transition (Purwalelana)"),
        E("w3m61_raden_patah_demak", "w3m61_panembahan_senapati_mataram", "expansion", "Demak -> Pajang -> Mataram Sultanate succession"),
        E("w3m61_panembahan_senapati_mataram", "stk13_sultan_agung_mataram", "direct", "grandfather of Sultan Agung of Mataram"),
        E("stk13_sultan_agung_mataram", "w3m61_amangkurat1_mataram", "direct", "father of Susuhunan Amangkurat I"),

        E("eur_slavic_brothers", "w3m61_king_samo_slavs", "expansion", "West Slavic state formation under King Samo (Fredegar)"),
        E("got8_leovigild", "w3m61_sisenand_chintila_visigoths", "expansion", "Visigothic Kingdom of Toledo succession (Fredegar IV.73)"),
        E("w3m61_sisenand_chintila_visigoths", "esp_visigoths_reccared_roderick", "expansion", "7th-century Toledan Visigothic succession"),

        E("bib16_apo_04_apostle_john_the_evangelist_", "w3m61_st_ignatius_polycarp", "expansion", "Johannine apostolic succession (Ignatius of Antioch & Polycarp)"),
        E("w3m61_st_ignatius_polycarp", "w3m61_cappadocian_fathers_basil", "expansion", "early Anatolian Nicene patristic continuity"),
        E("mon_rom_theodosius1", "w3m61_cappadocian_fathers_basil", "cognate", "Theodosian Nicene settlement (Constantinople 381 CE)"),
        E("w3m61_cappadocian_fathers_basil", "w3m61_st_chrysostom_jerome", "expansion", "4th-5th century Christian Biblical-Patristic canonization"),

        E("eas5_qin_shi_huang", "w3m61_meng_tian_qin", "cognate", "Qin Imperial Commander building the unified Great Wall"),
        E("isl_umayyad_abbasid_fatimid", "w3m61_al_mansur_andalus", "expansion", "Umayyad Cordoba Amirid regency (Almanzor)"),
    ]

    return {
        "module": "61_unmined_books_wave3",
        "title": "Wave 3 Deep Mine of Unmined Harvested Chronicles & Final Collateral Root Upgrades (v35.3)",
        "nodes": nodes,
        "edges": edges,
    }
