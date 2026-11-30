"""Module 62: Wave 4 Deep Mine of Remaining Harvested Chronicles & 100% Directed Coverage Upgrade (v35.4).

Upgrades the final remaining collateral_other node (cb_luke3_complete_chain)
onto a direct biblical parent chain from Nathan ben David, achieving 100.00%
forward directed Adamic coverage across all non-source_meta Biblically Connected
nodes (0 collateral_predecessor, 0 collateral_other), while mining 20 additional
sovereigns, historians, and chronologers from remaining unmined books in
sources/biblical_research_harvest/:
- Gregory of Tours (History of the Franks: Syagrius, St. Guntram, St. Martin)
- Vahram's Chronicle of Cilician Armenia & Hewsen (Leo II, Leo V Lusignan, Amira houses)
- David Malo (Hawaiian Antiquities) & Leo Wiener (Africa & Discovery of America)
- G.E. Harvey (History of Burma: Wareru of Pegu & King Thibaw Min)
- Eusebius / Scaliger (Thesaurus Temporum) & James Tod (Man Singh I & Sawai Jai Singh II)
- Broomhall (The Chinese Empire: Xu Guangqi & Matteo Ricci) & Book of Han (Ban Gu & Ban Zhao)
- Hereward Records, Armorial of Jersey (de Carteret), Life of John Knox & Gookin Genealogy
"""

from . import E, N


def build_module():
    nodes = [
        # --- 1. Gregory of Tours (History of the Franks) ---
        N(
            "w4m62_syagrius_soissons",
            "Syagrius ('King of the Romans' at Soissons)",
            "europe_norse",
            18,
            "r. 464–486 CE",
            "Last Western Roman Magistrate of Northern Gaul; Defeated at Soissons (486)",
            ["Gregory of Tours (History of the Franks II.27)", "Chronicle of Fredegar"],
            "Son of Magister Militum Aegidius ruling the Gallo-Roman Kingdom of Soissons before Clovis I's Frankish unification.",
            altNames=["Afranius Syagrius"],
        ),
        N(
            "w4m62_king_guntram_burgundy",
            "St. King Guntram of Burgundy & Orléans",
            "europe_norse",
            19,
            "r. 561–592 CE",
            "Merovingian King of Burgundy & Patron Preserved in Gregory of Tours",
            ["Gregory of Tours (History of the Franks IV–IX)", "Chronicle of Fredegar IV"],
            "Son of Chlothar I who preserved the Merovingian realm of Burgundy alongside Brunhilda and young Chlothar II.",
            altNames=["St. Guntram", "Gontran of Burgundy"],
        ),
        N(
            "w4m62_st_martin_gregory_tours",
            "St. Martin of Tours & St. Gregory of Tours",
            "europe_norse",
            19,
            "c. 316–594 CE",
            "Patron Bishop of Gaul & Gallo-Roman Senatorial Chronicler of the Franks",
            ["Gregory of Tours (History of the Franks I–X)", "Sulpicius Severus (Vita Martini)"],
            "Gallo-Roman bishop-historian whose Ten Books of Histories preserve universal biblical-to-Merovingian genealogy.",
            altNames=["Gregorius Turonensis", "Martin of Tours"],
            major=True,
        ),
        # --- 2. Vahram's Chronicle of Cilician Armenia & Hewsen ---
        N(
            "w4m62_king_leo2_oshin_cilicia",
            "Kings Leo II (III) & Oshin of Cilician Armenia",
            "iranian",
            21,
            "r. 1269–1320 CE",
            "Hethumid Monarchs of Cilician Armenia & Patrons of Royal Illumination",
            ["Vahram's Chronicle of the Armenian Kingdom in Cilicia", "Smbat Sparapet"],
            "Sons and heirs of King Hethum I and Queen Zabel maintaining Armenian sovereignty in Sis against Mamluk Egypt.",
            altNames=["Lewon II", "Oshin of Armenia"],
        ),
        N(
            "w4m62_king_leo5_lusignan_armenia",
            "King Leo V Lusignan (Last King of Cilician Armenia)",
            "iranian",
            22,
            "1342–1393 CE",
            "Final Crowned Monarch of Cilician Armenia; Buried at Saint-Denis, Paris",
            ["Vahram's Chronicle Continuation", "Jean Dardel", "Robert Hewsen (Armenian Ottoman Nobility)"],
            "Cypriot-Hethumid prince uniting Cilician Armenian crown heritage directly into Western European royal courts.",
            altNames=["Lewon V Lusignan"],
            major=True,
        ),
        N(
            "w4m62_armenian_amira_houses",
            "Armenian Amira Houses of Constantinople (Dadian, Balian & Bezjian)",
            "iranian",
            24,
            "18th–19th c. CE",
            "Hereditary Imperial Architects, Mint Directors & Community Patrons of Ottoman Istanbul",
            ["Robert H. Hewsen (In Search of Armenian Nobility, 1987)"],
            "Post-medieval Armenian noble-patrician lineages bridging historical Anatolian/Cilician families into modern history.",
            altNames=["Balian Architects", "Dadian Amiras"],
        ),
        # --- 3. David Malo (Hawaiian Antiquities) & Leo Wiener ---
        N(
            "w4m62_paao_pili_hawaii_comparative",
            "High Priest Pa'ao & King Pili-Kaaiea (Malo / Fornander Voyaging)",
            "biblical",
            19,
            "c. 11th–12th c. CE Trad.",
            "Tahitian-Hawaiian Navigator & Royal Dynasty Founder in David Malo & Fornander",
            ["David Malo (Hawaiian Antiquities / Moolelo Hawaii)", "Fornander Vol. 2 (1880)"],
            "19th-century Hawaiian historian David Malo & Fornander chronicle Pa'ao's southern voyage installing Pili-Kaaiea.",
            altNames=["Paao", "Pilikaaiea"],
        ),
        N(
            "w4m62_umi_a_liloa_comparative",
            "King Umi-a-Liloa of Hawai'i Island (Malo / Fornander Vol. 2)",
            "biblical",
            21,
            "c. 16th c. CE",
            "Unifier Sovereign of the Six Districts of Hawai'i; Ancestor of Kamehameha I",
            ["David Malo (Hawaiian Antiquities)", "Abraham Fornander (Polynesian Race Vol. 2, 1880)"],
            "Central classical Hawaiian sovereign whose lineal chant links Pili-Kaaiea toward Alapainui and Kamehameha I.",
            altNames=["Umi son of Liloa"],
        ),
        N(
            "w4m62_wiener_afro_atlantic_chronicle",
            "Leo Wiener Comparative Afro-Atlantic Historiography (1920)",
            "african",
            22,
            "1920–1922 CE Hist.",
            "Comparative Study of Mali-Manding Maritime Voyages & Trans-Atlantic Lexicons",
            ["Leo Wiener (Africa and the Discovery of America Vol. 2, 1922)"],
            "Scholarly comparative monograph analyzing Mandinka/Mali royal-commercial contacts following Mansa Abubakari II.",
            altNames=["Leo Wiener Afro-Atlantic"],
        ),
        # --- 4. G.E. Harvey (History of Burma: Wareru & Thibaw Min) ---
        N(
            "w4m62_king_wareru_hanthawaddy",
            "King Wareru of Hanthawaddy Pegu (Dhammasattha Lawgiver)",
            "vedic",
            21,
            "r. 1287–1307 CE",
            "Founder of the Hanthawaddy Kingdom in Lower Burma After the 1287 Pagan Fall",
            ["G.E. Harvey (History of Burma, 1925)", "Razadarit Ayedawbon"],
            "Promulgated the Wareru Dhammathat legal code across Mon-Burmese Lower Burma.",
            altNames=["Magadu", "Chao Fa Rua"],
        ),
        N(
            "w4m62_king_thibaw_mandalay",
            "King Thibaw Min & Queen Supayalat (Last Konbaung Monarchs)",
            "vedic",
            25,
            "r. 1878–1885 CE",
            "11th & Final Konbaung Sovereign of Burma at Mandalay Palace",
            ["G.E. Harvey (History of Burma, 1925)", "Glass Palace Chronicle Continuation"],
            "Son of King Mindon Min and final heir of Alaungpaya's Konbaung dynasty at Mandalay.",
            altNames=["Thibaw Min", "Supayalat"],
            major=True,
        ),
        # --- 5. Eusebius / Scaliger & James Tod (Rajput Rajasthan) ---
        N(
            "w4m62_joseph_justus_scaliger",
            "Joseph Justus Scaliger (Thesaurus Temporum, 1606)",
            "europe_norse",
            23,
            "1540–1609 CE",
            "Founder of Scientific Comparative Chronology & Reconstructor of Eusebius's Greek Chronicon",
            ["Eusebius / J.J. Scaliger (Thesaurus Temporum, 1606)", "De Emendatione Temporum"],
            "Unified Biblical, Babylonian, Egyptian (Manetho), and Olympiad eras via Jerome's and Syncellus's Eusebius.",
            altNames=["Joseph Scaliger"],
        ),
        N(
            "w4m62_raja_man_singh1_amber",
            "Raja Man Singh I of Amber (Kachwaha Rajput General)",
            "vedic",
            22,
            "1550–1614 CE",
            "Sovereign of Amber-Jaipur (Solar Kuswaha via Kusha) & Navaratna of Akbar",
            ["James Tod (Annals and Antiquities of Rajasthan Vol. 1, 1829)", "Ain-i-Akbari"],
            "Head of the Solar Kushwaha house descended from Kusha son of Rama, governing Bengal, Bihar & Kabul.",
            altNames=["Mirza Raja Man Singh"],
            major=True,
        ),
        N(
            "w4m62_sawai_jai_singh2_jaipur",
            "Maharaja Sawai Jai Singh II of Jaipur (Founder of Jaipur & Jantar Mantar)",
            "vedic",
            24,
            "r. 1699–1743 CE",
            "Astronomer-King Who Founded Pink City Jaipur & Built Five Observatory Centers",
            ["James Tod (Annals and Antiquities of Rajasthan)", "Zij-i Muhammad Shahi"],
            "Descendant of Man Singh I who fused Sanskrit jyotisha, Ptolemaic-Ulugh Beg tables, and European astronomy.",
            altNames=["Sawai Jai Singh"],
            major=True,
        ),
        # --- 6. Book of Han & Broomhall (The Chinese Empire) ---
        N(
            "w4m62_ban_gu_ban_zhao_han",
            "Ban Biao, Ban Gu & Ban Zhao (Book of Han / Hanshu Historians)",
            "chinese",
            16,
            "3–116 CE",
            "Imperial Historians of Eastern Han Who Authored the Standard Hanshu Annals",
            ["Han Shu", "Marshall Broomhall (The Chinese Empire, 1907)", "Sima Qian Shiji"],
            "Father, son, and China's foremost female scholar-historian compiling the Former Han imperial & noble genealogies.",
            altNames=["Ban Gu", "Ban Zhao (Cao Dagu)"],
            major=True,
        ),
        N(
            "w4m62_xu_guangqi_matteo_ricci",
            "Paul Xu Guangqi & Matteo Ricci (Sino-Biblical Chronological Bridge)",
            "chinese",
            23,
            "1562–1633 CE",
            "Ming Grand Secretary Who Translated Euclid & Anchored Chinese-Biblical Scholarship",
            ["Marshall Broomhall (The Chinese Empire, 1907)", "Ming Shi"],
            "United Late Ming astronomical calendar reform under Emperor Wanli/Chongzhen with Western Biblical historiography.",
            altNames=["Xu Guangqi", "Li Madou (Matteo Ricci)"],
            major=True,
        ),
        # --- 7. Hereward, Armorial of Jersey, John Knox & Gookin Genealogy ---
        N(
            "w4m62_hereward_the_wake",
            "Hereward the Wake of Bourne & Ely (1070–1071 CE)",
            "europe_norse",
            20,
            "c. 1035–c. 1085 CE",
            "Lincolnshire Anglo-Saxon Resistance Leader Chronicled in Gesta Herewardi",
            ["Hereward Records and Papers (1620–1940)", "Gesta Herewardi", "Domesday Book"],
            "Bridged pre-Conquest Mercian-Lincolnshire thegnly families into Anglo-Norman Fenland charters.",
            altNames=["Hereward of Bourne"],
            major=True,
        ),
        N(
            "w4m62_de_carteret_jersey",
            "House of de Carteret (Seigneurs of St. Ouen, Jersey & New Jersey)",
            "europe_norse",
            21,
            "1002–1776 CE",
            "Norman-Channel Islands Barons & Royalist Proprietors of Carolina & New Jersey",
            ["J. Bertrand Payne (Armorial of Jersey)", "Royal Jersey Charters"],
            "Norman-descended island dynasty linked to Sir George Carteret, Vice-Chamberlain to Charles II.",
            altNames=["Carteret of St. Ouen", "Sir George Carteret"],
            major=True,
        ),
        N(
            "w4m62_regent_moray_john_knox",
            "Regent James Stewart (Earl of Moray) & John Knox",
            "europe_norse",
            22,
            "1514–1572 CE",
            "Regent of Scotland for James VI & Scottish Reformation Leader at St Giles",
            ["Thomas M'Crie (Life of John Knox)", "Scots Peerage"],
            "Half-brother of Mary, Queen of Scots who shaped early Stewart governance prior to James VI/I's union of crowns.",
            altNames=["Earl of Moray", "John Knox"],
            major=True,
        ),
        N(
            "w4m62_daniel_gookin_kent_virginia",
            "Maj.-Gen. Daniel Gookin of Kent, Cork, Virginia & Massachusetts",
            "europe_norse",
            23,
            "1612–1687 CE",
            "Anglo-Irish Planter, Virginia Burgess & Superintendent of Praying Indians in New England",
            ["F.W. Gookin (History & Genealogy of the Gookin Family, 1912)", "New England Charters"],
            "Illustrates early 17th-century Kent -> Munster -> Jamestown -> Cambridge family migration across English atlases.",
            altNames=["Daniel Gookin"],
        ),
    ]

    edges = [
        # --- Final Single-Node Upgrade Achieving 100.00% Directed Forward Adamic Coverage ---
        E("bib16_dav_10_nathan_ben_david_son_by_bath", "cb_luke3_complete_chain", "direct", "Luke 3:31: Nathan ben David -> Complete 41-Link Luke 3:23-31 Lineage"),

        # --- Gregory of Tours ---
        E("rom3_augustus", "w4m62_syagrius_soissons", "expansion", "late Western Roman provincial magistrate command in Gaul"),
        E("w4m62_syagrius_soissons", "mon_fra_clovis1", "cognate", "defeated by Clovis I at Battle of Soissons (486 CE)"),
        E("mon_fra_chlothar1", "w4m62_king_guntram_burgundy", "direct", "father of St. King Guntram of Burgundy (Gregory of Tours)"),
        E("w3m61_cappadocian_fathers_basil", "w4m62_st_martin_gregory_tours", "expansion", "4th-6th c. Nicene Patristic -> Gallo-Roman historiography"),
        E("w4m62_king_guntram_burgundy", "w4m62_st_martin_gregory_tours", "cognate", "Merovingian Burgundy royal patronage of Gregory of Tours"),

        # --- Cilician Armenia & Ottoman Amiras ---
        E("bib59_hethum_i_cilicia", "w4m62_king_leo2_oshin_cilicia", "direct", "Hethumid royal heirs of Sis (Vahram's Chronicle)"),
        E("w4m62_king_leo2_oshin_cilicia", "w4m62_king_leo5_lusignan_armenia", "expansion", "Hethumid -> Lusignan crown of Cilician Armenia"),
        E("w4m62_king_leo5_lusignan_armenia", "w4m62_armenian_amira_houses", "expansion", "post-Cilician Armenian patrician continuity (Hewsen 1987)"),

        # --- David Malo & Leo Wiener ---
        E("bib59_nuu_polynesian_flood", "w4m62_paao_pili_hawaii_comparative", "expansion", "Fornander Vol. 2 / Malo comparative southern voyaging tradition"),
        E("w4m62_paao_pili_hawaii_comparative", "w4m62_umi_a_liloa_comparative", "expansion", "Malo Moolelo Hawaii: Pili-Kaaiea -> Liloa -> Umi-a-Liloa"),
        E("w4m62_paao_pili_hawaii_comparative", "amp_poly_kumulipo", "parallel", "Malo / Kumulipo parallel Pili-Wakea genealogical chant"),
        E("w4m62_umi_a_liloa_comparative", "amp_poly_kumulipo", "parallel", "Malo / Kumulipo parallel ancestral line toward Kamehameha I"),
        E("bib59_mansa_uli_abubakari2", "w4m62_wiener_afro_atlantic_chronicle", "expansion", "Wiener 1922 comparative Afro-Atlantic Mandinka scholarship"),

        # --- Burma (Wareru & Thibaw Min) ---
        E("bur8_narathihapate", "w4m62_king_wareru_hanthawaddy", "expansion", "1287 CE Lower Burma Pegu-Hanthawaddy succession"),
        E("bur8_mindon_min", "w4m62_king_thibaw_mandalay", "direct", "father of King Thibaw Min of Mandalay (Harvey 1925)"),

        # --- Scaliger & Rajasthan ---
        E("w3m61_st_chrysostom_jerome", "w4m62_joseph_justus_scaliger", "expansion", "Jerome Latin Chronicon -> Scaliger Thesaurus Temporum (1606)"),
        E("ind_raj_marwar_amber", "w4m62_raja_man_singh1_amber", "direct", "Solar Kachwaha lineage to Raja Man Singh I (Tod)"),
        E("w4m62_raja_man_singh1_amber", "w4m62_sawai_jai_singh2_jaipur", "expansion", "Kachwaha succession Amber -> Jaipur"),

        # --- China (Book of Han & Matteo Ricci) ---
        E("eas5_han_guangwu", "w4m62_ban_gu_ban_zhao_han", "cognate", "Eastern Han imperial historians (Hanshu)"),
        E("chn11_ming_wanli", "w4m62_xu_guangqi_matteo_ricci", "cognate", "Wanli court Sino-European astronomy & translation"),

        # --- Hereward, Jersey, Scotland & Gookin ---
        E("eur_wessex_alfred_norman", "w4m62_hereward_the_wake", "expansion", "Anglo-Saxon Fenland resistance at Ely (1070-1071 CE)"),
        E("pc_william_conqueror_kids", "w4m62_de_carteret_jersey", "expansion", "Anglo-Norman Channel Islands seigneurial continuity (Payne)"),
        E("eng_stuart_great_britain", "w4m62_regent_moray_john_knox", "expansion", "Stewart Regency & Scottish Reformation court (M'Crie)"),
        E("w4m62_de_carteret_jersey", "w4m62_daniel_gookin_kent_virginia", "expansion", "17th-c. Anglo-Irish-Colonial Virginia & New England gentry horizon"),
    ]

    return {
        "module": "62_unmined_books_wave4",
        "title": "Wave 4 Deep Mine of Remaining Harvested Chronicles & 100% Directed Coverage Upgrade (v35.4)",
        "nodes": nodes,
        "edges": edges,
    }
