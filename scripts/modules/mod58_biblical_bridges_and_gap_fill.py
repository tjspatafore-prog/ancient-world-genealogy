"""Module 58: Biblical Bridges & Missing Chronological Gap-Fill (v35.0).

Adds 23 curated intermediate historical and genealogical bridge nodes identified
during the v35.0 Atlas Gap Audit + 250-doc Biblical Research Harvest:
- Phoenician & Levantine: Ahiram & Ithobaal of Byblos, Mesha of Moab
- Second Temple & Davidic Exilarchs: Hananiah ben Zerubbabel, Mar Huna, Mar Zutra II
- Anatolian / Neo-Hittite / Phrygian: Kuzi-Teshub of Carchemish, Mita of Mushki (Midas)
- Pre-Islamic Arabia: Malik ibn Fahm al-Azdi, Yasir Yuhan'im & Shammar Yahri'sh
- Byzantine Interregnum & Komnenoi: Manuel Erotikos Komnenos, Isaac I Komnenos, Romanos IV Diogenes
- European & Steppe: Gundahar of Burgundy, Athanaric of the Thervingi, Urien Rheged, Piast the Wheelwright, Grand Prince Geza of Hungary
- Sahel & West Africa: Kaya Magan Cisse, Tunka Manin of Ghana, Muhammad Rumfa of Kano
- Maritime Southeast Asia: Ken Arok & Kertanegara of Singhasari -> Raden Wijaya (Majapahit)
"""

from . import E, N


def build_module():
    nodes = [
        # --- 1. Phoenician & Levantine Bridges ---
        N(
            "gap58_ahiram_byblos",
            "Ahiram of Byblos (Phoenician King)",
            "levant_egypt",
            11,
            "c. 1000 BCE",
            "King of Byblos (Gebal); Earliest Monumental Phoenician Alphabetic Royal Inscription",
            ["KAI 1 (Ahiram Sarcophagus Inscription)", "Biblical Sidon/Gebal Tradition"],
            "Royal Phoenician inscription at Byblos linking Bronze-to-Iron Age Sidonian/Canaanite kingship toward Tyrian dynasties.",
            altNames=["Ahirom", "Ahiram of Gebal"],
            major=True,
        ),
        N(
            "gap58_itthobaal_ahiram_son",
            "Ithobaal (son of Ahiram of Byblos)",
            "levant_egypt",
            12,
            "c. 980 BCE",
            "King of Byblos; Dedicator of the Ahiram Sarcophagus",
            ["KAI 1 (Byblos Inscription)", "Phoenician Royal Epigraphy"],
            "Explicitly named 'Ittobaal son of Ahiram, King of Gebal' in the earliest dated alphabetic royal epitaph.",
            altNames=["Ittobaal of Byblos", "Pillesbaal"],
        ),
        N(
            "gap58_mesha_moab",
            "Mesha of Moab (Mesha Stele / 2 Kings 3)",
            "levant_egypt",
            12,
            "c. 840 BCE",
            "King of Moab; Author of the Dhiban Mesha Stele Naming 'House of David'",
            ["2 Kings 3:4-27", "KAI 181 (Mesha Stele / Moabite Stone)"],
            "Primary epigraphic bridge synchronizing Lot's Moabite line with the Omride Dynasty and the House of David.",
            altNames=["Mesha King of Moab"],
            major=True,
        ),
        # --- 2. Second Temple & Babylonian Exilarchate Bridges ---
        N(
            "gap58_hananiah_ben_zerubbabel",
            "Hananiah ben Zerubbabel",
            "biblical",
            13,
            "c. 500 BCE",
            "Davidic Heir of Zerubbabel; Ancestor Line of Late Second Temple Exilarchs",
            ["1 Chronicles 3:19-21", "Seder Olam Zutta"],
            "Direct biblical generational step connecting Zerubbabel to the post-exilic Davidic houses.",
            altNames=["Hananiah son of Zerubbabel"],
        ),
        N(
            "gap58_huna_ii_exilarch",
            "Mar Huna (Early Babylonian Exilarch Line)",
            "biblical",
            17,
            "c. 170–210 CE",
            "Resh Galuta (Exilarch) of Babylon; Contemporary of Judah ha-Nasi",
            ["Seder Olam Zutta", "Iggeret Rav Sherira Gaon", "Talmudic Bavli"],
            "Bridges post-Zerubbabel Davidic descent into the formal Sasanian-era Resh Galuta succession in Babylonia.",
            altNames=["Huna Resh Galuta"],
        ),
        N(
            "gap58_mar_zutra_ii",
            "Mar Zutra II (Exilarch of Mahoza)",
            "biblical",
            18,
            "c. 495–520 CE",
            "30th Babylonian Exilarch & Leader of Autonomous Jewish Mahoza",
            ["Seder Olam Zutta", "Sherira Gaon", "Byzantine & Persian Chronicles"],
            "Critical Davidic bridge between Sasanian Exilarchs and Bostanai (earliest Islamic-era Exilarch).",
            altNames=["Mar Zutra ben Huna"],
            major=True,
        ),
        # --- 3. Anatolian, Neo-Hittite & Phrygian Synchronisms ---
        N(
            "gap58_kuzi_teshub_carchemish",
            "Kuzi-Teshub (Great King of Carchemish)",
            "mesopotamian",
            10,
            "c. 1180–1150 BCE",
            "Surviving Hittite Viceroy Who Preserved Royal Lineage After Hattusa Fell",
            ["Luwian Hieroglyphic Seals (Lidice / Malatya / Gürün Inscriptions)"],
            "Demonstrates continuous Hittite-Luwian royal dynasty from Suppiluliuma II across the Bronze Age Collapse to Syro-Hittite states.",
            altNames=["Kuzi-Tešub"],
        ),
        N(
            "gap58_mita_mushki_midas",
            "Mita of Mushki (King Midas of Phrygia)",
            "greek",
            12,
            "c. 738–696 BCE",
            "King of Mushki/Phrygia Synchronizing Biblical Meshech with Sargon II",
            ["Assyrian Annals of Sargon II (Dur-Sharrukin)", "Eusebius", "Herodotus"],
            "Synchronizes Japhetic Meshech (Mushki) with classical Greek Midas and Neo-Assyrian imperial chronology.",
            altNames=["Midas of Phrygia", "Mita of the Mushki"],
            major=True,
        ),
        # --- 4. Pre-Islamic Arabia Bridges ---
        N(
            "gap58_malik_ibn_fahm_azdi",
            "Malik ibn Fahm al-Azdi",
            "arabian",
            17,
            "c. 2nd–3rd c. CE",
            "Kahlanite Azd Migration Chief of Yemen, Oman & Hira",
            ["al-Tabari", "Ibn al-Kalbi (Jamharat al-Nasab)", "Kashf al-Ghumma"],
            "Links Kahlanite Qahtani tribes northward into Oman and the Lakhmids of al-Hirah.",
            altNames=["Malik b. Fahm"],
        ),
        N(
            "gap58_yasir_yuhanim_himyar",
            "Yasir Yuhan'im & Shammar Yahri'sh",
            "arabian",
            17,
            "c. 275–312 CE",
            "Unifier Kings of Saba, Dhu-Raydan, Hadramaut & Yamanat",
            ["Musnad Sabaic Epigraphy (CIH / Ja 656)", "Himyarite King Lists"],
            "Primary epigraphic bridge between ancient Sabaean mukarribs (Karib'il Watar) and the later Tubba kings of Himyar.",
            altNames=["Shammar Yuhar'ish", "Yasirum Yuhan'im"],
            major=True,
        ),
        # --- 5. Byzantine Interregnum & Komnenoi Bridges ---
        N(
            "gap58_manuel_erotikos_komnenos",
            "Manuel Erotikos Komnenos",
            "europe_norse",
            19,
            "c. 955–1020 CE",
            "Byzantine Strategos under Basil II; Progenitor of the Komnenos Dynasty",
            ["Michael Psellus", "Nicephorus Bryennius", "Anna Komnene (Alexiad)"],
            "Patriarch of the Komnenid house rising under Basil II in Paphlagonia and Thrace.",
            altNames=["Manuel Komnenos"],
        ),
        N(
            "gap58_isaac_i_komnenos",
            "Emperor Isaac I Komnenos",
            "europe_norse",
            20,
            "c. 1007–1060 CE (r. 1057–1059)",
            "Byzantine Emperor; First Komnenid Ruler",
            ["Michael Psellus (Chronographia)", "John Skylitzes", "Bryennius"],
            "Bridges the post-Macedonian succession after Basil II directly into the Komnenian restoration under Alexios I.",
            altNames=["Isaakios I Komnenos"],
            major=True,
        ),
        N(
            "gap58_romanos_iv_diogenes",
            "Emperor Romanos IV Diogenes",
            "europe_norse",
            20,
            "c. 1030–1072 CE (r. 1068–1071)",
            "Byzantine Emperor at Manzikert; Military Predecessor to Alexios I",
            ["Michael Attaleiates", "Anna Komnene (Alexiad)", "Zonaras"],
            "Critical Cappadocian imperial bridge prior to Alexios I Komnenos and the Byzantine Calabrian exodus (Spadafora/Maniakes era).",
            altNames=["Romanus IV Diogenes"],
        ),
        # --- 6. European, Gothic, Burgundian, Celtic & Steppe Bridges ---
        N(
            "gap58_gundahar_burgundy",
            "Gundahar of Burgundy (Gunther)",
            "europe_norse",
            18,
            "d. 436 CE",
            "King of the Rhine Burgundians (Worms); Prototype of Nibelungen Gunther",
            ["Prosper of Aquitaine", "Olympiodorus", "Lex Burgundionum"],
            "Historical Rhine Burgundian ruler bridging late Roman foederati confederations to Gundobad of Lyon.",
            altNames=["Gundicar", "Gunther of Worms"],
            major=True,
        ),
        N(
            "gap58_athanaric_visigoths",
            "Athanaric (Judge of the Thervingi Goths)",
            "europe_norse",
            18,
            "d. 381 CE",
            "Gothic Iudex Who Signed the Danube Treaty with Valens & Died in Constantinople",
            ["Ammianus Marcellinus", "Jordanes (Getica)", "Zosimus"],
            "Direct Gothic chronological bridge between Ermanaric's Pontic realm and Fritigern's Balkan crossing.",
            altNames=["Athanaricus"],
        ),
        N(
            "gap58_urien_rheged",
            "Urien Rheged (King of Hen Ogledd)",
            "europe_norse",
            18,
            "c. 550–590 CE",
            "Brythonic Northern British King Celebrated by Taliesin",
            ["Historia Brittonum (Nennius)", "Book of Taliesin", "Harleian Genealogies"],
            "North British Cumbric/Hen Ogledd sovereign bridging Coel Hen to Llywarch Hen and Strathclyde.",
            altNames=["Urbgen of Rheged"],
        ),
        N(
            "gap58_piast_wheelwright",
            "Piast the Wheelwright & Siemowit",
            "europe_norse",
            19,
            "c. 9th c. CE",
            "Founding Patriarch of the Polish Piast Dynasty at Gniezno",
            ["Gallus Anonymus (Gesta Principum Polonorum)", "Chronica Polonorum"],
            "Bridges Lech/Slavic foundational legend directly to Mieszko I's historical Christian Polish kingdom.",
            altNames=["Piast Kołodziej", "Siemowit"],
        ),
        N(
            "gap58_geza_of_hungary",
            "Grand Prince Géza of Hungary",
            "europe_norse",
            19,
            "c. 940–997 CE",
            "Grand Prince of the Magyars; Father of King St. Stephen I",
            ["Anonymus (Gesta Hungarorum)", "Simon of Kéza", "Thietmar of Merseburg"],
            "Bridges Álmos & Árpád's conquest-era steppe federation directly to the Christian Kingdom of Hungary.",
            altNames=["Géza Árpád", "Deuso"],
        ),
        # --- 7. Sahel & West African Empire Bridges ---
        N(
            "gap58_kaya_magan_cisse",
            "Kaya Magan Cissé (Founder of Wagadu / Ghana)",
            "african",
            19,
            "c. 770–790 CE",
            "Soninke Founder of the Cissé Dynasty of the Ghana Empire (Wagadu)",
            ["Tarikh al-Sudan", "Tarikh al-Fattash", "Soninke Oral Wagadu Traditions"],
            "Trans-Saharan Sahelian bridge connecting Maghrebi/Berber trade traditions to West African imperial statehood.",
            altNames=["Kaya Maga Cisse", "Dinga Cisse"],
            major=True,
        ),
        N(
            "gap58_tunka_manin_ghana",
            "Tunka Manin (Emperor of Ghana / Koumbi Saleh)",
            "african",
            20,
            "c. 1062–1076 CE",
            "Soninke Sovereign Described in al-Bakri's Book of Highways and Kingdoms",
            ["Abu Ubayd al-Bakri (1068 CE)", "Ibn Khaldun (Kitab al-Ibar)"],
            "Historical 11th-century bridge between the Soninke Ghana Empire and Sundiata Keita's Empire of Mali.",
            altNames=["Tenkamenin"],
            major=True,
        ),
        N(
            "gap58_muhammad_rumfa_kano",
            "Muhammad Rumfa (Sarki of Kano)",
            "african",
            21,
            "r. 1463–1499 CE",
            "20th King of Kano; Reformer Advised by al-Maghili",
            ["Kano Chronicle", "al-Maghili (Obligations of Princes)"],
            "Extends the Bayajidda / Bagauda Kano chronicle into Songhai-era West African Islamic scholarship and governance.",
            altNames=["Sarki Muhammadu Rumfa"],
        ),
        # --- 8. Maritime Southeast Asian Singhasari-Majapahit Bridges ---
        N(
            "gap58_ken_aurok_singhasari",
            "Ken Arok (Sri Rajasa of Singhasari)",
            "southeast_asia",
            20,
            "r. 1222–1227 CE",
            "Founder of the Rajasa Dynasty of Tumapel-Singhasari (East Java)",
            ["Pararaton (Book of Kings)", "Nagarakertagama (Desawarnana)"],
            "Javanese imperial bridge linking older Indic-Mataram traditions into the Rajasa dynasty of Singhasari.",
            altNames=["Sri Ranggah Rajasa"],
        ),
        N(
            "gap58_kertanegara_singhasari",
            "Kertanegara (Last King of Singhasari)",
            "southeast_asia",
            20,
            "r. 1268–1292 CE",
            "Great Javanese Sovereign Whose Heir & Son-in-Law Founded Majapahit",
            ["Nagarakertagama", "Pararaton", "Yuan Shi (Mongol-Javanese Annals)"],
            "Direct royal bridge to Raden Wijaya, founder of the Majapahit Empire.",
            altNames=["Sri Maharajadiraja Kertanagara"],
            major=True,
        ),
    ]

    edges = [
        # Phoenician & Levantine
        E("bib_sidon", "gap58_ahiram_byblos", "expansion", "Byblos / Phoenician succession from Sidon"),
        E("gap58_ahiram_byblos", "gap58_itthobaal_ahiram_son", "direct", "father of (KAI 1 inscription)"),
        E("gap58_itthobaal_ahiram_son", "cls3_abibaal", "expansion", "successor in Phoenician coastal kingship"),
        E("bib_lot", "gap58_mesha_moab", "expansion", "Moabite royal line of Lot"),

        # Second Temple & Exilarchs
        E("dav_zerubbabel", "gap58_hananiah_ben_zerubbabel", "direct", "father of (1 Chronicles 3:19)"),
        E("gap58_hananiah_ben_zerubbabel", "gap58_huna_ii_exilarch", "expansion", "Davidic Resh Galuta continuity"),
        E("gap58_huna_ii_exilarch", "gap58_mar_zutra_ii", "expansion", "Exilarch succession"),
        E("gap58_mar_zutra_ii", "mod_exilarchs_bostanai", "expansion", "direct Davidic Exilarch line to Bostanai"),

        # Anatolian & Phrygian synchronisms
        E("hit7_suppiluliuma2", "gap58_kuzi_teshub_carchemish", "expansion", "Neo-Hittite successor at Carchemish"),
        E("gap58_kuzi_teshub_carchemish", "aklr_neo_11_sargon_ii_722_705_bce", "cognate", "Assyrian absorption of Carchemish (717 BCE)"),
        E("bib_meshech", "gap58_mita_mushki_midas", "cognate", "Mushki / Phrygian identification"),
        E("gap58_mita_mushki_midas", "aklr_neo_11_sargon_ii_722_705_bce", "syncretic", "Sargon II annals synchronism (Mita of Mushki)"),

        # Pre-Islamic Arabia
        E("ar4_kahlan", "gap58_malik_ibn_fahm_azdi", "expansion", "Kahlan -> Azd migration line"),
        E("anc11_karibil_watar_saba", "gap58_yasir_yuhanim_himyar", "expansion", "Saba-Himyarite royal succession"),
        E("gap58_yasir_yuhanim_himyar", "ar4_tubba_abu_karib", "expansion", "unified Himyar-Saba succession to Tubba"),

        # Byzantine interregnum & Komnenoi
        E("mon_rom_basil2", "gap58_manuel_erotikos_komnenos", "expansion", "Paphlagonian military lineage under Basil II"),
        E("gap58_manuel_erotikos_komnenos", "gap58_isaac_i_komnenos", "direct", "father of Isaac I Komnenos"),
        E("gap58_isaac_i_komnenos", "gap58_romanos_iv_diogenes", "expansion", "imperial predecessor bridge"),
        E("gap58_isaac_i_komnenos", "mon_rom_alexios1", "direct", "uncle of Emperor Alexios I Komnenos"),
        E("gap58_romanos_iv_diogenes", "mon_rom_alexios1", "expansion", "military succession to Alexios I"),

        # Europe, Gothic, Burgundian, Celtic & Steppe
        E("ger_mascou_confederations", "gap58_gundahar_burgundy", "expansion", "Rhine Burgundian kingship"),
        E("gap58_gundahar_burgundy", "ger14_gundobad_burgundy", "expansion", "Burgundian royal succession"),
        E("got8_ermanaric", "gap58_athanaric_visigoths", "expansion", "Gothic leadership continuity"),
        E("gap58_athanaric_visigoths", "ger14_kniva_fritigern_goths", "syncretic", "Thervingi Danube crossing synchronism"),
        E("cel13_coel_hen", "gap58_urien_rheged", "expansion", "Coeling / Rheged royal descent"),
        E("gap58_urien_rheged", "cel13_llywarch_hen_powys", "cognate", "Hen Ogledd cousin / Coeling houses"),
        E("gap58_urien_rheged", "cel13_riderch_hael_strathclyde", "syncretic", "Northern Brythonic alliance (Arfderydd)"),
        E("eur_slavic_brothers", "gap58_piast_wheelwright", "expansion", "Lechitic Gniezno succession"),
        E("gap58_piast_wheelwright", "eur_poland_mieszko", "direct", "Piast dynastic ancestor"),
        E("gap58_piast_wheelwright", "eur6_mieszko1", "direct", "Piast dynastic ancestor"),
        E("eur6_almos", "gap58_geza_of_hungary", "direct", "great-grandfather of Grand Prince Geza"),
        E("eur42_almos_arpad_stephen", "gap58_geza_of_hungary", "expansion", "Arpadian succession to Geza"),

        # Sahel & West Africa
        E("ber_branes_botr", "gap58_kaya_magan_cisse", "cognate", "trans-Saharan Amazigh-Wagadu tradition"),
        E("gap58_kaya_magan_cisse", "gap58_tunka_manin_ghana", "expansion", "Soninke Wagadu royal succession"),
        E("gap58_tunka_manin_ghana", "af_sundiata", "expansion", "Sahelian imperial succession (Ghana -> Mali)"),
        E("af_hausa_kano", "gap58_muhammad_rumfa_kano", "expansion", "Kano Chronicle royal succession"),

        # Southeast Asia (Singhasari -> Majapahit)
        E("ind_rishis_vasishtha_agastya", "gap58_ken_aurok_singhasari", "cognate", "Agastya / Shaivite royal legitimation in Java"),
        E("gap58_ken_aurok_singhasari", "gap58_kertanegara_singhasari", "direct", "Rajasa dynastic ancestor of Kertanegara"),
        E("gap58_kertanegara_singhasari", "sea_java_raden_wijaya", "direct", "father-in-law & predecessor of Raden Wijaya"),
    ]

    return {
        "module": "58_biblical_bridges_and_gap_fill",
        "title": "Biblical Bridges & Chronological Gap-Fill (v35.0)",
        "nodes": nodes,
        "edges": edges,
    }
