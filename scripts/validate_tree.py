import json
from collections import Counter, deque
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "world_genealogy.json"


def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def find_reachable(nodes_by_id, edges, start_id, allowed_types):
    adj = {nid: [] for nid in nodes_by_id}
    for e in edges:
        if e["type"] in allowed_types:
            adj[e["from"]].append(e["to"])
            adj[e["to"]].append(e["from"])
    q = deque([start_id])
    visited = {start_id}
    while q:
        curr = q.popleft()
        for nxt in adj[curr]:
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)
    return visited


def find_path(nodes_by_id, edges, start_id, end_id, allowed_types):
    adj = {nid: [] for nid in nodes_by_id}
    for e in edges:
        if e["type"] in allowed_types:
            adj[e["from"]].append((e["to"], e))
            adj[e["to"]].append((e["from"], e))
    q = deque([(start_id, [(start_id, None)])])
    visited = {start_id}
    while q:
        curr, path = q.popleft()
        if curr == end_id:
            return path
        for nxt, edge in adj[curr]:
            if nxt not in visited:
                visited.add(nxt)
                q.append((nxt, path + [(nxt, edge)]))
    return None


def main():
    data = load_data()
    nodes = data["nodes"]
    edges = data["edges"]
    traditions = data["traditions"]

    nodes_by_id = {}
    for n in nodes:
        assert n["id"] not in nodes_by_id, f"Duplicate node ID: {n['id']}"
        assert n["tradition"] in traditions, f"Unknown tradition: {n['tradition']}"
        assert n.get("node_type") in ("person", "dynasty_cluster", "source_meta"), f"Invalid node_type on {n['id']}: {n.get('node_type')}"
        nodes_by_id[n["id"]] = n

    valid_rel_types = {"parent_of", "spouse_of", "successor_of", "contemporary_of", "foe_or_ally_of", "motif_parallel"}
    for idx, e in enumerate(edges):
        assert e["from"] in nodes_by_id, f"Edge {idx} missing from: {e['from']}"
        assert e["to"] in nodes_by_id, f"Edge {idx} missing to: {e['to']}"
        assert e["type"] in data["metadata"]["linkTypes"], f"Unknown edge type: {e['type']}"
        assert e.get("relation_type") in valid_rel_types, f"Invalid relation_type on edge {idx}: {e.get('relation_type')}"

    trad_counts = Counter(n["tradition"] for n in nodes)
    edge_counts = Counter(e["type"] for e in edges)

    print(f"VALIDATED OK: {len(nodes)} individuals/nodes, {len(edges)} edges")
    print("\nNodes by tradition:")
    for k, v in trad_counts.most_common():
        print(f"  - {traditions[k]['label']}: {v}")
    print("\nEdges by link type:")
    for k, v in edge_counts.most_common():
        print(f"  - {k}: {v}")

    # Verify index.html JS syntax, World Map pin nodeIds & World Map arc endpoints
    import re, subprocess, tempfile
    html_path = Path(__file__).resolve().parent.parent / "index.html"
    if html_path.exists():
        html = html_path.read_text(encoding="utf-8")
        js = re.findall(r"<script>([\s\S]*?)</script>", html)[-1]
        with tempfile.NamedTemporaryFile(suffix=".js", delete=False, mode="w", encoding="utf-8") as tmp:
            tmp.write(js)
            tmp_name = tmp.name
        r = subprocess.run(["node", "--check", tmp_name], capture_output=True, text=True)
        assert r.returncode == 0, f"JS syntax error: {r.stderr}"
        pins = re.findall(r'nodeId:"([^"]+)"', js)
        missing_pins = [p for p in pins if p not in nodes_by_id]
        assert not missing_pins, f"Broken World Map pin nodeIds: {missing_pins}"
        pin_ids = set(re.findall(r'\{\s*id:"(pin_[^"]+)"', js))
        arc_refs = re.findall(r'from:"(pin_[^"]+)",\s*to:"(pin_[^"]+)"', js)
        bad_arcs = [(a, b) for a, b in arc_refs if a not in pin_ids or b not in pin_ids]
        assert not bad_arcs, f"Broken World Map arc pin IDs: {bad_arcs}"
        assert len(pins) >= 100, f"Expected >= 100 World Map pins in v35.5, found {len(pins)}"
        assert len(arc_refs) >= 130, f"Expected >= 130 World Map arcs in v35.5, found {len(arc_refs)}"
        for req_id in ("view-spatafore", "spataforeContainer", "view-research", "researchContainer", "view-bibresearch", "bibresearchContainer"):
            assert req_id in html, f"Missing v35 UI container/tab id in index.html: {req_id}"
        print(f"\nUI VERIFIED OK: JS syntax valid + all {len(pins)} World Map pins & {len(arc_refs)} arcs + Spatafore-Montenegro, Surname Research & Biblical Research tabs resolve cleanly")

    # Enforce Adam & Noahic connectivity across all core/Noahic modules while tracking Pending Bridge items
    non_dna_ids = {n["id"] for n in nodes if n["tradition"] != "dna"}
    reachable_adam = find_reachable(nodes_by_id, edges, "bib_adam", {"direct", "expansion", "cognate", "syncretic"})
    reachable_noah = find_reachable(nodes_by_id, edges, "bib_noah", {"direct", "expansion", "cognate", "syncretic"})
    assert reachable_adam == reachable_noah, "Adam and Noah reachable sets must match"

    bib_conn_ids = set()
    pending_ids = set()
    for n in nodes:
        assert isinstance(n.get("biblicalConnected"), bool), f"Missing biblicalConnected bool on {n['id']}"
        assert n["biblicalConnected"] == (n["id"] in reachable_adam), f"Mismatched biblicalConnected on {n['id']}"
        if n["tradition"] != "dna":
            if n["biblicalConnected"]:
                bib_conn_ids.add(n["id"])
            else:
                pending_ids.add(n["id"])

    unexpected_pending = [nid for nid in sorted(pending_ids) if not (nid.startswith("amp_") or nid.startswith("unb_") or nid in {"afr_buganda_kintu", "afr_kongo_lukeni", "afr_zimbabwe_mutota"})]
    assert not unexpected_pending, f"Unexpected non-DNA nodes disconnected from Adam/Noah: {unexpected_pending[:10]}"
    dna_total = sum(1 for n in nodes if n["tradition"] == "dna")
    print(f"SCOPE GATE OK: {len(bib_conn_ids)} Biblically Connected + {len(pending_ids)} Pending Bridge (All non-DNA={len(non_dna_ids)}, DNA={dna_total})")

    tests = [
        ("bib_noah", "rus_vladimir_great", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Slavs & Rus' -> St. Vladimir of Kiev"),
        ("bib_noah", "irl_niall_brian_boru", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Magog -> Fenius Farsa -> Milesius -> Niall & Brian Boru"),
        ("bib_noah", "chn_masudi_abur_lotsatis", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> 'Abur -> Lotsatis (1st King of China in Mas'udi)"),
        ("bib_noah", "chn_fuxi_nuwa", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Yonton (4th Son) / Fo-hi -> Fuxi & Nüwa (China)"),
        ("bib_noah", "arm_hayk_pat", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Togarmah -> Hayk (Armenia)"),
        ("bib_noah", "ber_branes_botr", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Ham -> Canaan -> Mazigh -> Berber Branes & Botr"),
        ("bib_noah", "sud_jaaliyyin_abbas", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Shem -> Abraham -> Ishmael -> Muhammad -> Ja'aliyyin of Sudan"),
        ("bib_noah", "tib_nyatri_songtsen", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Vaivasvata Manu -> Mahasammata/Okkaka -> Nyatri Tsenpo (Tibet)"),
        ("bib_moses", "eg_osarseph_bithiah", {"direct", "expansion", "cognate", "syncretic"}, "Moses -> Egyptian Osarseph / Musaeus / King of Cush"),
        ("jud_solomon", "eth_menelik", {"direct", "expansion"}, "King Solomon + Sheba -> Menelik I of Ethiopia"),
        ("bib_noah", "mug_akbar_aurangzeb", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Turk -> Oghuz -> Genghis Khan -> Timur -> Babur -> Mughal Emperors"),
        ("bib_noah", "ott_mehmed2_suleiman", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Turk/Oghuz -> Seljuks -> Osman I -> Suleiman the Magnificent"),
        ("bib_noah", "eng_stuart_great_britain", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Wessex/Scottish/Tudor Lines -> King James I of Great Britain"),
        ("bib_noah", "por_braganza_restoration", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Tubal/Iberia -> Afonso I Henriques -> Aviz & Braganza of Portugal"),
        ("bib_noah", "rus_romanov_peter_great", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Russ/Slavs -> Rurik -> Yaroslav -> Romanovs & Peter the Great"),
        ("bib_noah", "sng_sonni_askia_timbuktu", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Shem/Joktan (Yemen) -> Za-Al-Ayaman -> Sonni Ali & Askia the Great (Songhai/Timbuktu)"),
        ("bib_noah", "esp_ferdinand_isabella_habsburg", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Tubal (Mariana 1699) -> Visigoths -> Pelayo -> Ferdinand & Isabella"),
        ("bib_noah", "pal_odenathus_zenobia", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Shem -> King Solomon (Tadmor/Palmyra) -> Aretas -> Queen Zenobia"),
        ("bib_noah", "asm_records_past_inscriptions", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Shem -> Asshur -> George Smith Eponym Canon & Records of the Past (Sennacherib/Hezekiah)"),
        ("bib_noah", "mal_parameswara_iskandar", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Javan -> Alexander (Iskandar Zulkarnain) -> Malay Annals -> Parameswara (Malacca!)"),
        ("bib_adam", "cb_sopanim_2enoch", {"direct", "expansion"}, "Adam -> Seth -> Lamech -> Nir + Sopanim -> Melchizedek (2 Enoch 70-71)"),
        ("bib_noah", "eur_ice_erik_leif", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Norse Ynglings -> Ingolfur Arnarson (Iceland) -> Erik the Red -> Leif Erikson (Vinland)"),
        ("bib_noah", "tib_ladakh_sengge_namgyal", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Tibet Yarlung -> Skyid-lde Nyi-ma-mgon -> Sengge Namgyal (Ladakh)"),
        ("bib_noah", "ind_raj_mewar_sisodia", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Vaivasvata Manu -> Rama -> Lava -> Bappa Rawal -> Maharana Pratap (Mewar Rajputs)"),
        ("bib_noah", "stp_moghul_said_haidar", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Turk -> Genghis Khan -> Chagatai -> Tughlugh Timur -> Tarikh-i-Rashidi (Moghulistan)"),
        ("bib_esau", "jos_haman_amalekite", {"direct", "expansion"}, "Esau -> Eliphaz -> Amalek -> King Agag -> Haman (Josephus Ant. VI.7 & XI.6)"),
        ("bib_esau", "jos_herod_armenia_cilicia", {"direct", "expansion"}, "Esau -> Idumea -> Herod the Great -> Kings Tigranes V/VI of Armenia & Roman Consuls"),
        ("bib_abraham", "jos_sparta_lycurgus_leonidas", {"direct", "expansion", "cognate", "syncretic"}, "Abraham -> Sparta Charter (1 Macc 12:21 / Josephus XII.4.10) -> King Leonidas I"),
        ("bib_abraham", "grk_heracles", {"direct", "expansion", "cognate", "syncretic"}, "Abraham + Keturah -> Epher (Africa) -> Heracles Marriage (Josephus Ant. I.15)"),
        ("bib_noah", "eur42_jadwiga_jagiello", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Rus' Yaroslav -> Poland/Hungary -> Queen Jadwiga & Jagiello (Lithuania)"),
        ("bib_noah", "fam_washington_jefferson", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Wessex -> Edward III -> George Washington & Thomas Jefferson"),
        ("jud_perez", "jud_david", {"direct", "expansion"}, "Perez -> Hezron -> Ram -> Amminadab -> Nahshon -> Salmon -> Boaz -> Obed -> Jesse -> King David (Individual)"),
        ("jud_david", "dav_zerubbabel", {"direct", "expansion"}, "King David -> Solomon -> Individual 20 Kings of Judah -> Jehoiachin -> Zerubbabel"),
        ("has_mattathias", "jos_tigranes6_armenia", {"direct", "expansion"}, "Mattathias -> Simon Thassi -> John Hyrcanus I -> Jannaeus -> Hyrcanus II -> Alexandra -> Mariamne I -> Prince Alexander -> Armenia Tigranes VI"),
        ("bib_abraham", "tri_dan", {"direct", "expansion"}, "Abraham -> Rotheus -> Bilhah -> Tribe of Dan (Testament of Naphtali / Ginzberg)"),
        ("chr41_sheshan_jarha_egypt", "chr2_elishama", {"direct", "expansion"}, "Sheshan -> Ahlai + Jarha the Egyptian -> 13-Generation Pedigree to Elishama (1 Chr 2:34-41)"),
        ("pri_eleazar_zadok", "bib16_pri_14_high_priest_onias_iv_built_l", {"direct", "expansion"}, "Zadok I -> ... -> Jehozadak -> Jeshua -> Jaddua -> Onias I -> Simon I -> Onias II -> Simon II -> Onias III -> Onias IV"),
        ("eg_menes", "grk_aegyptus_danaus", {"direct", "expansion", "syncretic"}, "Menes -> Dynasties I–XVIII -> Horemheb/Harmais -> Danaus (Manetho Fr. 50/53)"),
        ("grk_inachus_io", "jos_sparta_lycurgus_leonidas", {"direct", "expansion", "cognate", "syncretic"}, "Inachus -> Perseus -> Heracles -> Eurysthenes -> Agiad Kings of Sparta (Leonidas I)"),
        ("grk_aeneas", "grk_romulus_remus", {"direct", "expansion"}, "Aeneas -> Silvius -> 14 Kings of Alba Longa -> Numitor -> Rhea Silvia -> Romulus"),
        ("rom3_julius_caesar", "mon_rom_caligula", {"direct", "expansion"}, "Julius Caesar -> Julia Minor -> Atia -> Octavia Minor -> Antonia Minor -> Germanicus -> Caligula"),
        ("cls3_abibaal", "cls3_hannibal_barca", {"direct", "expansion"}, "Abibaal -> Hiram I -> Ethbaal I -> Mattan I -> Dido (Carthage) -> Hamilcar -> Hannibal Barca"),
        ("eg_ptolemies_complete", "cls3_ptolemy_mauretania", {"direct", "expansion"}, "Ptolemies -> Cleopatra VII -> Cleopatra Selene II -> King Ptolemy of Mauretania"),
        ("akl_01_tudiya", "aklr_neo_17_ashur_uballit_ii_612_609_bce", {"direct", "expansion"}, "Tudiya -> Adasi -> Ashur-uballit I -> Shalmaneser III -> Sennacherib -> Ashur-uballit II (Complete AKL)"),
        ("mes_hammurabi", "babr_10_06_crown_prince_belshazzar_dani", {"direct", "expansion"}, "Hammurabi -> Samsu-iluna -> Kassites -> Nabopolassar -> Nebuchadnezzar II -> Nabonidus -> Belshazzar"),
        ("per4_achaemenes", "grk_alexander", {"direct", "expansion", "cognate"}, "Achaemenes -> Cyrus the Great -> Atossa + Darius I -> Xerxes I -> Darius III -> Stateira II + Alexander"),
        ("bib_togarmah", "mod_geo_giorgi_2011", {"direct", "expansion", "syncretic"}, "Togarmah -> Kartlos -> Parnavaz I -> Mirian III -> Vakhtang Gorgasali -> Bagrationis -> Living Prince Giorgi (2011)"),
        ("tab_adnan_21gen_quraysh", "mod_abdullah2_hussein_iman", {"direct", "expansion"}, "Adnan -> 21-Gen Quraysh -> Prophet Muhammad -> Fatimah -> Hasan -> 24 Qatadid Sharifs -> Living King Abdullah II"),
        ("ar4_abd_shams", "mon_isl_abdarrahman1", {"direct", "expansion"}, "Abd Shams -> Umayyah -> Marwan I -> Abd al-Malik -> Hisham -> Abd al-Rahman I of Cordoba"),
        ("ved_ikshvaku", "indr_ay3_28_brihatkshaya_gen_95", {"direct", "expansion"}, "Ikshvaku -> 95-Gen Solar Ayodhya Spine -> Rama -> Kusha -> Brihadbala -> Brihatkshaya"),
        ("chn_yu_xia", "chnr_zho_36_34_king_nan_last_zhou_king", {"direct", "expansion", "cognate"}, "Yu the Great -> 17 Xia Kings -> 30 Shang Kings -> 34 Zhou Kings to King Nan"),
        ("mng_borte_chino", "mug_akbar_aurangzeb", {"direct", "expansion"}, "Börte Čino -> Alan Qo'a -> Bodončar -> Tumbinai -> Timur (Barlas) -> Babur -> Akbar"),
        ("bib_magog", "celr_tdd1_13_lugh_l_mfada_king_40_yrs_vic", {"direct", "expansion", "syncretic"}, "Magog -> Nemed -> Tat -> Dian Cécht -> Cian + Ethniu (Balor) -> Lugh Lámfada"),
        ("eur_ynglings_skjoldungs", "mon_eng_william1", {"direct", "expansion"}, "Yngvi-Freyr -> Harald Fairhair -> Rollo of Normandy -> Robert I -> William the Conqueror"),
        ("rus_rurik_dynasty", "mon_fra_henry1", {"direct", "expansion"}, "Rurik -> Igor & Olga -> Vladimir -> Yaroslav the Wise -> Anne of Kiev + Henry I of France"),
        ("bib_noah", "roy6_prince_george", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Wessex -> Victoria -> Elizabeth II -> King Charles III -> Prince William -> Prince George (Living 2026)"),
        ("rus_vladimir_great", "eur6_john3_sobieski", {"direct", "expansion", "cognate"}, "Vladimir of Kiev -> Maria Dobroniega + Casimir I -> Queen Jadwiga + Jagiello -> John III Sobieski"),
        ("eur_ice_erik_leif", "chr6_leif_erikson", {"direct", "expansion"}, "Iceland Landnamabok -> Erik the Red -> Leif Erikson (Vinland / North America)"),
        ("eur_wal_cunedda", "mon_eng_henry7", {"direct", "expansion"}, "Cunedda -> Rhodri Mawr -> Hywel Dda -> Llywelyn the Great -> Owen Tudor -> King Henry VII"),
        ("ind5_lava", "chr6_maharana_pratap", {"direct", "expansion"}, "Rama -> Lava -> Bappa Rawal -> Rana Kumbha -> Rana Sanga -> Maharana Pratap"),
        ("mon_eng_edward3", "fam6_george_washington", {"direct", "expansion"}, "King Edward III -> Colonial Virginia Gateway -> President George Washington"),
        ("bib_heth", "eg_ramesses2", {"direct", "expansion", "cognate", "syncretic"}, "Heth -> Hittite Hattusili III -> Maathorneferure + Pharaoh Ramesses II"),
        ("mit7_artatama1", "eg_akhenaten", {"direct", "expansion", "cognate", "syncretic"}, "Mitanni Artatama I -> Tushratta -> Tadukhepa + Pharaoh Akhenaten"),
        ("bib_elam", "babr_3_10_burna_buriash_ii_amarna_lett", {"direct", "expansion", "cognate", "syncretic"}, "Shem -> Elam -> Untash-Napirisha + Kassite King Burna-Buriash II"),
        ("bib_ishmael", "bib16_her_08_tetrarch_herod_antipas_phasa", {"direct", "expansion", "cognate", "syncretic"}, "Ishmael -> Nebaioth -> Aretas IV (2 Cor 11:32) -> Phasaelis + Herod Antipas"),
        ("ar4_sayf_ibn_dhi_yazan", "unb_afr_idris_alooma", {"direct", "expansion", "cognate", "syncretic"}, "Himyar Sayf ibn Dhi Yazan -> Kanem-Bornu Sayfawa -> Mai Idris Alooma"),
        ("af_eweka1", "unb_afr_queen_idia", {"direct", "expansion", "cognate", "syncretic"}, "Oranmiyan -> Eweka I -> Oba Ewuare -> Queen Idia of Benin"),
        ("jk_jimmu", "jpn7_emperor_naruhito", {"direct", "expansion", "cognate", "syncretic"}, "Emperor Jimmu -> Meiji -> Taisho -> Showa -> Akihito -> Living Emperor Naruhito (2026)"),
        ("grkr_aeo_12_neleus_of_pylos", "unb_grk_aristotle", {"direct", "expansion", "cognate", "syncretic"}, "Neleus of Pylos -> Solon -> Plato -> Aristotle -> Alexander"),
        ("chn_yandi", "unb_sea_gia_long", {"direct", "expansion", "cognate", "syncretic"}, "Shennong (Yandi) -> Lac Long Quan -> Dai Viet -> Emperor Gia Long"),
        ("ind_rishis_vasishtha_agastya", "unb_sea_jayavarman7", {"direct", "expansion", "cognate", "syncretic"}, "Vasishtha/Kaundinya -> Funan & Angkor -> Jayavarman VII"),
        ("mon_rom_basil1", "rus_vladimir_great", {"direct", "expansion", "cognate", "syncretic"}, "Basil I -> Romanos II -> Anna Porphyrogenita + St. Vladimir of Kiev"),
        ("mon_rom_michael8", "mon_ott_orhan", {"direct", "expansion", "cognate", "syncretic"}, "Michael VIII -> John VI Kantakouzenos -> Theodora + Sultan Orhan"),
        ("mon_rom_basil1", "mon_hre_otto1", {"direct", "expansion", "cognate", "syncretic"}, "Byzantine Macedonian House -> Empress Theophanu -> Otto II & Otto I (HRE)"),
        ("goth_amali_theoderic", "rom3_galla_placidia", {"direct", "expansion", "cognate", "syncretic"}, "Amali/Balti Goths -> Alaric I -> Ataulf + Empress Galla Placidia"),
        ("eur_greg_merovingians", "mon_fra_charles_martel", {"direct", "expansion", "cognate", "syncretic"}, "Merovech -> Clovis I -> Chlothar I -> Chlothar II -> Pepin of Herstal -> Charles Martel"),
        ("kas_gonanda_ashoka", "kas8_queen_didda", {"direct", "expansion", "cognate", "syncretic"}, "Kashmir Rajatarangini: Gonanda -> Lalitaditya -> Queen Didda"),
        ("ceylon_vijaya_mahinda", "lka8_parakramabahu1", {"direct", "expansion", "cognate", "syncretic"}, "Mahavamsa: Vijaya -> Devanampiya Tissa -> Dutthagamani -> Parakramabahu I"),
        ("burma_abhiraza_tagaung", "bur8_bayinnaung", {"direct", "expansion", "cognate", "syncretic"}, "Glass Palace Chronicle: Abhiraza -> Anawrahta -> Bayinnaung of Burma"),
        ("tib_nyatri_songtsen", "tib8_fifth_dalai_lama", {"direct", "expansion", "cognate", "syncretic"}, "Blue Annals: Nyatri Tsenpo -> Trisong Detsen -> Sakya Pandita -> 5th Dalai Lama"),
        ("mon_ott_suleiman1", "ott8_abdulmejid2_osmanoglu", {"direct", "expansion", "cognate", "syncretic"}, "Suleiman the Magnificent -> Hurrem -> Kosem -> Abdulhamid II -> Osmanoğlu (2026)"),
        ("irl_niall_brian_boru", "mon_eng_james1", {"direct", "expansion", "cognate", "syncretic"}, "Niall/Fergus -> Kenneth MacAlpin -> Robert Bruce -> Mary Queen of Scots -> James VI & I"),
        ("mon_fra_charles6", "mon_eng_henry7", {"direct", "expansion", "cognate", "syncretic"}, "Charles VI of France -> Catherine of Valois + Owen Tudor -> King Henry VII"),
        ("mon_rom_septimius_severus", "mon_rom_severus_alexander", {"direct", "expansion", "cognate", "syncretic"}, "Septimius Severus + Syrian Empress Julia Domna -> Julia Maesa -> Severus Alexander"),
        ("mon_rom_scipio_africanus", "mon_rom_gracchi", {"direct", "expansion", "cognate", "syncretic"}, "Scipio Africanus -> Cornelia Africana -> Tiberius & Gaius Gracchus"),
        ("sud_cush_nuba_beja", "mon_isl_al_mamun", {"direct", "expansion", "cognate", "syncretic"}, "Christian Makuria: Qalidurut (Baqt 652) -> Georgios I -> Abbasid Caliph Al-Ma'mun"),
        ("sud_funj_sennar", "nub9_darfur_sulayman_solong", {"direct", "expansion", "cognate", "syncretic"}, "Funj Sultanate: Amara Dunqas -> Badi II -> Keira Sultanate of Darfur"),
        ("mon_ind_rajendra1", "sea_java_raden_wijaya", {"direct", "expansion", "cognate", "syncretic"}, "Rajendra Chola I (1025 Naval Expedition) -> Srivijaya & Majapahit"),
        ("mon_por_manuel1", "chr6_sultan_mahmud_shah", {"direct", "expansion", "cognate", "syncretic"}, "Manuel I of Portugal -> Afonso de Albuquerque (1511) -> Sultan Mahmud Shah of Malacca"),
        ("eur9_godfrey_bouillon", "byz8_manuel1_komnenos", {"direct", "expansion", "cognate", "syncretic"}, "Crusader Jerusalem: Melisende -> Amalric I + Maria Komnene -> Manuel I Komnenos"),
        ("mon_esp_philip5", "eur9_felipe6_leonor_2026", {"direct", "expansion", "cognate", "syncretic"}, "Philip V -> Charles III -> Alfonso XIII -> Juan Carlos I -> Living King Felipe VI (2026)"),
        ("mon_isl_ali", "mod_agakhan5_ismaili", {"direct", "expansion", "cognate", "syncretic"}, "Ali -> Fatimids (Al-Mu'izz Cairo) -> Al-Mustansir -> Nizar -> Living Aga Khan V (2026)"),
        ("mon_isl_saladin", "mon_hre_frederick2", {"direct", "expansion", "cognate", "syncretic"}, "Saladin -> Al-Adil -> Al-Kamil (1229 Treaty of Jaffa) -> Emperor Frederick II"),
        ("eur9_roger2_sicily", "isl10_al_idrisi", {"direct", "expansion", "cognate", "syncretic"}, "Norman King Roger II of Sicily -> Geographer Muhammad al-Idrisi"),
        ("mngr_imp_02_batu_khan_founder_of_golden_", "mon_ott_suleiman1", {"direct", "expansion", "cognate", "syncretic"}, "Batu Khan -> Golden Horde -> Crimean Khan Meñli Giray -> Sultan Suleiman the Magnificent"),
        ("bib_aram", "jud_david", {"direct", "expansion", "cognate", "syncretic"}, "Aram -> King Hazael of Damascus (Tel Dan Stele 'House of David') -> King David"),
        ("bib_lot", "ane10_mesha_moab", {"direct", "expansion", "cognate", "syncretic"}, "Lot -> Moab -> King Mesha (Mesha Stele 840 BCE)"),
        ("arm_hayk_pat", "aklr_neo_11_sargon_ii_722_705_bce", {"direct", "expansion", "cognate", "syncretic"}, "Hayk -> Urartu Argishti I (Yerevan 782 BCE) -> Rusa I vs Sargon II"),
        ("eur9_william2_orange", "liv10_willem_alexander_2026", {"direct", "expansion", "cognate", "syncretic"}, "Orange-Nassau -> Living King Willem-Alexander of the Netherlands (2026)"),
        ("mon_eng_victoria", "liv10_harald5_haakon_2026", {"direct", "expansion", "cognate", "syncretic"}, "Queen Victoria -> Edward VII -> Queen Maud & Haakon VII -> Living King Harald V of Norway (2026)"),
        ("mon_por_john5", "liv10_emperor_pedro_brazil", {"direct", "expansion", "cognate", "syncretic"}, "Braganza Portugal -> Emperors Dom Pedro I & Dom Pedro II of Brazil"),
        ("per4_achaemenes", "anc11_antiochus1_commagene", {"direct", "expansion", "cognate", "syncretic"}, "Achaemenes -> Antiochus I of Commagene (Dual Persian-Macedonian Royal Pedigree)"),
        ("mon_rom_basil2", "roy11_tsar_simeon1_bulgaria", {"direct", "expansion", "cognate", "syncretic"}, "Byzantium -> Tsar Simeon I the Great of Bulgaria"),
        ("eas5_tang_gaozu", "chn11_emperor_gaozong_wu_zetian", {"direct", "expansion", "cognate", "syncretic"}, "Tang Gaozu -> Empress Regnant Wu Zetian of China"),
        ("unb_sea_mongkut_chulalongkorn", "asi11_thailand_rama10_2026", {"direct", "expansion", "cognate", "syncretic"}, "Chakri Siam -> King Bhumibol -> Living King Rama X of Thailand (2026)"),
        ("bib_ishmael", "ara11_saudi_salman_mbs_2026", {"direct", "expansion", "cognate", "syncretic"}, "Ishmael -> House of Saud -> Living King Salman & MBS (2026)"),
        ("mon_eng_victoria", "roy11_king_michael1_romania", {"direct", "expansion", "cognate", "syncretic"}, "Queen Victoria -> Queen Marie & King Michael I of Romania"),
        ("bib_japheth", "cls12_scipio_aemilianus", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Scipio Africanus -> Scipio Aemilianus (Eutropius/Florus)"),
        ("bib_shem", "har12_vajra_mathura", {"direct", "expansion", "cognate", "syncretic"}, "Shem -> Krishna -> Pradyumna -> Aniruddha -> Vajra (Harivamsha)"),
        ("bib_adam", "shh12_siyavash_farangis", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> Gayomart -> Kay Qobad -> Kay Kavus -> Siyavash (Shahnameh)"),
        ("bib_adam", "apo12_gondophares_indoparthia", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> St. Thomas -> King Gondophares (Abdias IX)"),
        ("bib_adam", "alx12_demetrius1_bactria", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> Alexander -> Seleucus -> Antiochus III -> Demetrius I of Bactria"),
        ("bib_adam", "arc12_merodach_baladan2", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> Sennacherib -> Merodach-Baladan II (L.W. King Chronicles)"),
        ("bib_japheth", "cel13_urien_rheged", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Coel Hen -> King Urien Rheged (Four Ancient Books of Wales)"),
        ("bib_noah", "shj13_king_goujian_yue", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Xia/Zhou -> King Goujian of Yue (Chavannes Shiji Vol. 5)"),
        ("bib_adam", "stk13_sho_hashi_ryukyu", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> Tokugawa -> King Sho Hashi of Ryukyu (Stokvis)"),
        ("bib_japheth", "ice13_sturla_thordarson_snorri", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Egill Skallagrimsson -> Snorri Sturluson (Landnamabok)"),
        ("bib_adam", "sam13_baba_rabba_samaria", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> Joshua -> Uzzi -> Baba Rabba of Samaria (Gaster)"),
        ("bib_japheth", "chr13_fabius_maximus_cunctator", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Scipio -> Fabius Maximus Cunctator (Basil Kennett)"),
        ("bib_adam", "prp14_aristeas_seventy_two", {"direct", "expansion", "cognate", "syncretic"}, "Adam -> Ptolemy II -> Aristeas & 72 Septuagint Elders (R.H. Charles)"),
        ("bib_noah", "bch14_bochart_gades_tartessus", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Canaan/Tarshish -> Phoenician Gades & Tartessus (Bochart)"),
        ("bib_japheth", "thu14_pericles_aspasia", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Themistocles -> Pericles & Aspasia (Thucydides)"),
        ("bib_japheth", "ger14_arminius_cherusci", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Augustus -> Arminius of the Cherusci (Mascou 1737)"),
        ("bib_japheth", "tib14_yeshe_o_guge", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Manu -> Nyima-Gon -> King Yeshe-O of Guge (Francke)"),
        ("bib_japheth", "eur14_charles7_joan_of_arc", {"direct", "expansion", "cognate", "syncretic"}, "Japheth -> Charlemagne -> King Charles VII & Joan of Arc (Mezeray)"),
        ("bib_noah", "sp57_princes_maletto_venetico", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Charlemagne -> Vermandois -> Lancia -> Pier Damiano Spadafora -> Princes of Maletto & Venetico"),
        ("bib_noah", "mn57_petrovic_njegos", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Duklja/Serbia -> Balsic -> Crnojevic -> Royal House of Petrovic-Njegos (Montenegro)"),
        ("bib_noah", "mn57_galicia_montenegro", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Tubal -> Spain -> Casa de Montenegro of Galicia & Asturias"),
        ("bib_noah", "hw57_bess_of_hardwick", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Edward III -> Pinchbeck -> Bess of Hardwick (Derbyshire)"),
        ("bib_noah", "hw57_william_hardwick_virginia", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Plantagenet/English Roots -> William Hardwick of Westmoreland Co., Virginia"),
        ("bib_noah", "rm57_romero_de_pedraza", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Spain -> Capt. Bartolome Romero (1598 Onate) -> Romero de Pedraza (New Mexico)"),
        ("bib_noah", "vg57_diego_de_vargas_nm", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Spain -> Casa de Vargas (Seville 1248) -> Don Diego de Vargas (New Mexico 1692)"),
        ("bib_noah", "mn57_nicaragua_montenegro", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Tubal -> Spain -> Galicia Casa de Montenegro -> Nicaragua Montenegro Lines"),
        ("bib_noah", "rm57_spain_nicaragua_romero", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Spain -> Late-1800s Spanish Romero -> Nicaragua"),
        ("bib_noah", "vg57_germany_nicaragua_vargas", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Germany/Spain -> Late-1800s German-Nicaraguan & Vargas Highland Settlers"),
        ("bib_noah", "hw57_va_ky_in_hardwick", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> England -> VA -> Pulaski KY -> Morgan Co. IN -> Mattoon IL Hardwicks"),
        ("bib_noah", "gap58_itthobaal_ahiram_son", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Canaan -> Sidon -> Ahiram of Byblos -> Ithobaal (KAI 1)"),
        ("bib_noah", "gap58_mar_zutra_ii", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> David -> Zerubbabel -> Hananiah -> Mar Huna -> Mar Zutra II"),
        ("bib_noah", "gap58_yasir_yuhanim_himyar", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Shem -> Yoktan -> Saba -> Yasir Yuhan'im & Shammar Yahri'sh"),
        ("bib_noah", "gap58_romanos_iv_diogenes", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Basil II -> Manuel Erotikos -> Isaac I Komnenos -> Romanos IV Diogenes"),
        ("bib_noah", "gap58_gundahar_burgundy", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Mascou Confederations -> Gundahar of Burgundy (Worms)"),
        ("bib_noah", "gap58_tunka_manin_ghana", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Berbers -> Kaya Magan Cisse -> Tunka Manin (Ghana Empire)"),
        ("bib_noah", "gap58_kertanegara_singhasari", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Rishis -> Ken Arok -> Kertanegara (Singhasari -> Majapahit)"),
        ("bib_noah", "bib59_simon_the_just", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> David -> Zadok -> Jeshua -> Onias I -> Simon the Just -> Leontopolis"),
        ("bib_noah", "bib59_bar_rakib_samal", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Shem -> Aram -> Panamuwa -> Bar-Rakib of Sam'al (Zinjirli)"),
        ("bib_noah", "bib59_gebre_mesqel_aksum", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Solomon/Sheba -> Zoskales -> Endubis -> Ezana -> Kaleb -> Gebre Mesqel"),
        ("bib_noah", "bib59_hethum_i_cilicia", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Hayk -> Bagratuni Ani -> Ruben & Lewon I -> Hethum I of Cilicia"),
        ("bib_noah", "bib59_thiudimer_ostrogoths", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Magog -> Goths -> Ostrogotha -> Vinitharius -> Thiudimer -> Theoderic"),
        ("bib_noah", "bib59_abd_al_mumin_almohad", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Ham -> Canaan -> Berbers -> Ibn Tashfin -> Caliph Abd al-Mu'min (Almohads)"),
        ("bib_noah", "bib59_mansa_sulayman_mali", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Berbers -> Ghana -> Sundiata -> Mansa Uli & Abubakari II -> Mansa Sulayman"),
        ("bib_noah", "bib59_malik_al_zahir_pasai", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Malay Annals -> Merah Silu / Malik al-Saleh -> Malik al-Zahir of Samudera Pasai"),
        ("bib_noah", "amp_poly_kumulipo", {"direct", "expansion", "cognate", "syncretic", "parallel"}, "Noah -> Nu'u (Fornander Polynesian Flood) -> Wakea & Papa (Kumulipo Parallel)"),
        ("bib_noah", "w2m60_bohemond1_antioch", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Hauteville Robert Guiscard -> Prince Bohemond I of Antioch (William of Tyre)"),
        ("bib_noah", "w2m60_tsar_samuel_bulgaria", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Oghuz/Bulgar Dulo -> Asparukh -> Simeon I -> Tsar Samuel of Bulgaria"),
        ("bib_noah", "w2m60_codrus_athens", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Javan -> Cecrops -> King Codrus of Athens (Eusebius Chronicon)"),
        ("bib_noah", "w2m60_hojo_tokimune", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Fuxi -> Kotoamatsukami -> Jimmu -> Hojo Tokimasa -> Hojo Tokimune (Papinot)"),
        ("bib_noah", "w2m60_idris1_idris2_morocco", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Abraham -> Hasan -> Idris I & Idris II of Fez (Ibn Khaldun)"),
        ("bib_noah", "w2m60_king_offa_mercia", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Woden -> Penda -> King Offa of Mercia (Giles Chronicles)"),
        ("bib_noah", "w2m60_sayfawa_kanem_bridge", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Saba -> Sayf ibn Dhi Yazan -> Sayfawa Kanem-Bornu Diwan"),
        ("bib_noah", "w3m61_cinyras_paphos_cyprus", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Javan -> King Cinyras of Paphos (Cyprus, Cesnola)"),
        ("bib_noah", "w3m61_dionysius1_syracuse", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Hellen -> Deinomenids -> Dionysius I of Syracuse (Smith)"),
        ("bib_noah", "w3m61_joscelin1_edessa", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Baldwin II -> Counts Joscelin I & II of Edessa (Matthew of Edessa)"),
        ("bib_noah", "w3m61_panembahan_senapati_mataram", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Majapahit -> Raden Patah -> Panembahan Senapati of Mataram"),
        ("bib_noah", "w3m61_king_samo_slavs", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Japheth -> Slavs -> King Samo of Bohemia/Moravia (Fredegar)"),
        ("bib_noah", "w3m61_cappadocian_fathers_basil", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> St. John -> Ignatius/Polycarp -> Cappadocian Fathers St. Basil"),
        ("bib_noah", "w3m61_al_mansur_andalus", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Umayyads -> Al-Mansur / Almanzor of Cordoba (Hitti)"),
        ("bib_noah", "w4m62_king_guntram_burgundy", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Clovis I -> Chlothar I -> St. King Guntram of Burgundy (Gregory of Tours)"),
        ("bib_noah", "w4m62_king_leo5_lusignan_armenia", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Bagratuni -> Cilicia Hethum I -> Leo II -> Leo V Lusignan (Vahram)"),
        ("bib_noah", "w4m62_king_thibaw_mandalay", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Sakya -> Pagan -> Mindon Min -> King Thibaw Min of Mandalay (Harvey)"),
        ("bib_noah", "w4m62_sawai_jai_singh2_jaipur", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Manu -> Kusha -> Amber Raja Man Singh I -> Sawai Jai Singh II (Tod)"),
        ("bib_noah", "w4m62_xu_guangqi_matteo_ricci", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Ming Wanli -> Paul Xu Guangqi & Matteo Ricci (Broomhall 1907)"),
        ("bib_noah", "w4m62_hereward_the_wake", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Sceaf -> Wessex -> Hereward the Wake of Ely (Hereward Papers)"),
        ("bib_noah", "w4m62_de_carteret_jersey", {"direct", "expansion", "cognate", "syncretic"}, "Noah -> Rollo -> William I -> House of de Carteret of Jersey (Payne)"),
    ]

    print("\nSample Cross-Tradition Ancestry Paths:")
    for s, t, allowed, title in tests:
        path = find_path(nodes_by_id, edges, s, t, allowed)
        if t.startswith("gap58_") or t.startswith("bib59_") or t.startswith("w2m60_") or t.startswith("w3m61_") or t.startswith("w4m62_") or t == "amp_poly_kumulipo":
            assert path, f"Missing expected v35 gap-fill/harvest-mined path {s} -> {t}"
        print(f"\n[{title}]")
        if not path:
            print("  No path found under selected link types.")
        else:
            for step_i, (nid, edge) in enumerate(path):
                prefix = "  START: " if step_i == 0 else f"  --({edge['type']}: {edge['label']})--> "
                print(f"{prefix}{nodes_by_id[nid]['name']}")

    # Verify exhaustive downloadable reports (PDF, Markdown, CSV, JSONL + manifest)
    import csv
    reports_dir = Path(__file__).resolve().parent.parent / "reports"
    manifest_path = reports_dir / "report_manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        expected_n = len([n for n in nodes if n.get("biblicalConnected") is True])
        assert manifest["total_biblical_nodes"] == expected_n, f"Manifest count {manifest['total_biblical_nodes']} != {expected_n}"

        pdf_p = reports_dir / "Ancient_World_Genealogy_Complete_Report.pdf"
        md_p = reports_dir / "Ancient_World_Genealogy_AI_Parsed.md"
        csv_p = reports_dir / "Ancient_World_Genealogy_Data_Points.csv"
        jsonl_p = reports_dir / "Ancient_World_Genealogy_AI_Records.jsonl"
        for rp in (pdf_p, md_p, csv_p, jsonl_p):
            assert rp.exists() and rp.stat().st_size > 1024, f"Missing/empty report file: {rp}"

        with open(pdf_p, "rb") as pf:
            assert pf.read(5) == b"%PDF-", "Invalid PDF header"
        md_entries = sum(1 for line in md_p.read_text(encoding="utf-8").splitlines() if line.startswith("### ["))
        assert md_entries == expected_n, f"Markdown entry count {md_entries} != {expected_n}"
        with open(csv_p, "r", encoding="utf-8-sig", newline="") as cf:
            csv_rows = sum(1 for _ in csv.DictReader(cf))
        assert csv_rows == expected_n, f"CSV row count {csv_rows} != {expected_n}"
        jsonl_rows = [json.loads(line) for line in jsonl_p.read_text(encoding="utf-8").splitlines() if line.strip()]
        assert len(jsonl_rows) == expected_n, f"JSONL count {len(jsonl_rows)} != {expected_n}"

        # v33.0 Canonical Graph, Deduplication & Time-Travel Regression Assertions
        rec_by_id = {r["id"]: r for r in jsonl_rows}
        deprecated_ids = {
            "wal9_maelgwn_gwynedd", "gael9_conn_ceadchathach", "eur5_fenius_farsa",
            "cel13_owain_gwynedd", "cls12_agesilaus2_sparta", "ane10_alyattes_lydia",
            "ane10_gyges_lydia", "alx12_antiochus3_great", "thu14_perseus_macedon",
            "thu14_philip5_macedon", "thu14_polybius_megalopolis", "alx12_pyrrhus_epirus",
            "unb_grk_pyrrhus_epirus", "byz8_constantius2", "eur9_catherine_medici",
            "eur9_cosimo_medici", "eur9_marie_medici", "liv10_abraham_lincoln",
            "chn11_qing_yongzheng", "afr10_empress_eleni", "mon_eth_zara_yaqob",
            "prp14_amos_tekoa", "prp14_baruch_ben_neriah", "shh12_kay_kavus",
            "unb_kor_wang_geon", "unb_kor_yi_seonggye", "sam13_norden_ramesses3_medinet",
            "jos_labashi_marduk", "lka8_devanampiya_tissa", "tib8_trisong_detsen",
            "chr13_ussher_annals_4004", "bch14_bochart_phaleg_table",
            "eur14_fredegund_brunhilda_franks", "eur14_dagobert1_charles_martel",
        }
        assert not (deprecated_ids & set(nodes_by_id)), f"Deprecated dup IDs still present: {deprecated_ids & set(nodes_by_id)}"
        assert sum(1 for r in jsonl_rows if r["tradition"] == "americas_pacific") == 0, "Expected 0 americas_pacific biblically connected records"

        assert "Alfred" not in rec_by_id["eur_ymir_borr"]["lineage_path_from_adam"], "Ymir walked through Alfred/Wessex!"
        assert "Wessex" not in rec_by_id["eur_ymir_borr"]["lineage_path_from_adam"], "Ymir walked through Wessex!"
        for gid in ("eur5_king_arthur", "ger14_cassivellaunus_britain", "ger14_vercingetorix_arverni"):
            p = rec_by_id[gid]["lineage_path_from_adam"]
            assert "Broughton" not in p and "Anstey" not in p, f"{gid} routed through source_meta harmonizer: {p}"
        assert "MacAlpin" not in rec_by_id["eur5_mil_espaine"]["lineage_path_from_adam"], "Mil Espaine walked backward through MacAlpin!"
        assert "Leir" not in rec_by_id["eur5_locrinus"]["lineage_path_from_adam"] and "Lear" not in rec_by_id["eur5_locrinus"]["lineage_path_from_adam"], "Locrinus walked backward through Lear!"
        assert "Andrew I" not in rec_by_id["eur6_st_stephen1"]["lineage_path_from_adam"], "St. Stephen I walked backward through Andrew I!"
        noah_path = rec_by_id["bib_noah"]["lineage_path_from_adam"]
        assert "Sanchuniathon" not in noah_path and "Seth" in noah_path and "Lamech" in noah_path, f"Noah path non-canonical: {noah_path}"

        clovis_kids = {k["id"] for k in rec_by_id["mon_fra_clovis1"]["offspring"]}
        assert "mer8_clotilde_burgundy" not in clovis_kids and "ger14_gundobad_burgundy" not in clovis_kids, "Spouse/uncle leaked into Clovis offspring!"
        theo_kids = {k["id"] for k in rec_by_id["got8_theodoric_great"]["offspring"]}
        assert "ger14_odoacer_italy" not in theo_kids and "mon_fra_clovis1" not in theo_kids, "Rival/brother-in-law leaked into Theoderic offspring!"
        caes_kids = {k["id"] for k in rec_by_id["rom3_julius_caesar"]["offspring"]}
        assert not (caes_kids & {"ger14_vercingetorix_arverni", "ger14_cassivellaunus_britain", "ger14_ariovistus_suebi"}), "Military foes leaked into Caesar offspring!"
        meth_kids = {k["id"] for k in rec_by_id["bib_methuselah"]["offspring"]}
        assert "chn_chu_zhurong" not in meth_kids, "Pengzu motif parallel leaked into Methuselah offspring!"

        # v33.1 Audit Regression Assertions (5 Gemini Findings)
        odin_path = rec_by_id["eur_odin_ask_embla"]["lineage_path_from_adam"]
        for bad in ("Eliakim", "Burna-Buriash", "Twosret", "Akhenaten"):
            assert bad not in odin_path, f"Odin still routed via synchronism {bad}: {odin_path}"
        aeneas_path = rec_by_id["grk_aeneas"]["lineage_path_from_adam"]
        assert "Dido" not in aeneas_path and "Javan" in aeneas_path and "Dardanus" in aeneas_path, f"Aeneas path broken: {aeneas_path}"
        assert len(rec_by_id["nt_jesus"]["offspring"]) == 0, f"Jesus should have 0 parent_of offspring, got {rec_by_id['nt_jesus']['offspring']}"
        assert rec_by_id["nt_cradock_apostolic_missions"]["node_type"] == "source_meta", "Cradock should be source_meta"

        oengus_preds = {p["id"] for p in rec_by_id["cel13_oengus1_picts"]["predecessors"]}
        oengus_succs = {s["id"] for s in rec_by_id["cel13_oengus1_picts"]["successors"]}
        assert "cel13_bridei_mac_maelchon" in oengus_preds and "cel13_bridei_mac_maelchon" not in oengus_succs, "Predecessors/Successors split failed on Oengus I"

        wenc_path = rec_by_id["eur6_st_wenceslas1"]["lineage_path_from_adam"]
        for bad in ("Henry II", "Eleanor", "Bela III"):
            assert bad not in wenc_path, f"St. Wenceslas routed via later monarch {bad}: {wenc_path}"
        merovech_ids = [s["id"] for s in rec_by_id["mer8_merovech"]["shortest_path_from_adam"]]
        assert "mon_fra_clovis1" not in merovech_ids and "eur_greg_merovingians" not in merovech_ids, f"Merovech routed backward via Clovis I: {rec_by_id['mer8_merovech']['lineage_path_from_adam']}"

        assert "ger14_widukind_saxony" not in {k["id"] for k in rec_by_id["mon_fra_charlemagne"]["offspring"]}, "Widukind in Charlemagne offspring!"
        theo_kids2 = {k["id"] for k in rec_by_id["got8_theodoric_great"]["offspring"]}
        assert not (theo_kids2 & {"ger14_kniva_fritigern_goths", "ger14_radagaisus_stilicho"}), "Earlier Gothic foes in Theoderic offspring!"
        assert "mer8_fredegund" not in {k["id"] for k in rec_by_id["mon_fra_clovis1"]["offspring"]}, "Fredegund leaked into Clovis I offspring!"

        # v33.2 Final Edge-Label Polish Regression Assertions
        aug_kids = {k["id"] for k in rec_by_id["rom3_augustus"]["offspring"]}
        aug_hist = {k["id"] for k in rec_by_id["rom3_augustus"]["historical_links"]}
        assert not (aug_kids & {"ger14_arminius_cherusci", "ger14_maroboduus_marcomanni"}), "Germanic leaders leaked into Augustus offspring!"
        assert {"ger14_arminius_cherusci", "ger14_maroboduus_marcomanni"} <= aug_hist, "Germanic leaders missing from Augustus historical_links!"

        strutt_parents = {p["id"] for p in rec_by_id["bri_strutt_cassivellaunus_boadicea"]["parents"]}
        strutt_hist = {h["id"] for h in rec_by_id["bri_strutt_cassivellaunus_boadicea"]["historical_links"]}
        assert "grk_julius_augustus" not in strutt_parents and "grk_julius_augustus" in strutt_hist, "Julius Caesar/Augustus still parent_of Strutt British Kings!"

        eth_kids = {k["id"] for k in rec_by_id["mon_eng_ethelred2"]["offspring"]}
        eth_succs = {s["id"] for s in rec_by_id["mon_eng_ethelred2"]["successors"]}
        assert "mon_eng_canute" not in eth_kids and "mon_eng_canute" in eth_succs, "King Canute still in Ethelred II offspring instead of successors!"

        clovis_spouses = {s["id"] for s in rec_by_id["mon_fra_clovis1"]["spouses"]}
        clovis_hist = {h["id"] for h in rec_by_id["mon_fra_clovis1"]["historical_links"]}
        assert "got8_theodoric_great" not in clovis_spouses and "got8_theodoric_great" in clovis_hist, "Theoderic the Great still in Clovis I spouses!"

        aedan_preds = {p["id"] for p in rec_by_id["gael9_aedan_mac_gabrain"]["predecessors"]}
        aedan_hist = {h["id"] for h in rec_by_id["gael9_aedan_mac_gabrain"]["historical_links"]}
        assert "gael9_st_columba" not in aedan_preds and "gael9_st_columba" in aedan_hist, "St. Columba still in King Aedan predecessors!"

        # v34.1 Five-Surname Regional Expansion & 125-Doc Research Catalog Assertions
        cat_path = Path(__file__).resolve().parent.parent / "data" / "research_catalog.json"
        assert cat_path.exists(), "Missing data/research_catalog.json"
        cat = json.loads(cat_path.read_text(encoding="utf-8"))
        assert cat.get("max_docs") == 125, f"Expected max_docs == 125, got {cat.get('max_docs')}"
        cat_docs = cat.get("documents", [])
        assert 1 <= len(cat_docs) <= 125, f"Harvested doc count out of bounds: {len(cat_docs)}"
        for sk in ("spadafora", "montenegro", "hardwick", "romero", "vargas"):
            assert cat.get("by_surname", {}).get(sk, 0) > 0, f"Missing harvested docs for surname {sk}"

        assert "mon_hre_frederick2" not in {k["id"] for k in rec_by_id["sp57_bianca_federico_lancia"]["offspring"]}, "Frederick II leaked into Lancia offspring!"
        assert "mon_hre_frederick2" in {s["id"] for s in rec_by_id["sp57_bianca_federico_lancia"]["spouses"]}, "Frederick II missing from Bianca Lancia spouses!"
        assert "roy11_umberto1_victor3" not in {k["id"] for k in rec_by_id["mn57_queen_elena_montenegro"]["offspring"]}, "Savoy kings leaked into Queen Elena offspring!"
        assert "fam6_george_washington" not in {k["id"] for k in rec_by_id["hw57_william_hardwick_virginia"]["offspring"]}, "George Washington leaked into William Hardwick offspring!"
        assert "rm57_romero_de_pedraza" not in {k["id"] for k in rec_by_id["vg57_diego_de_vargas_nm"]["offspring"]}, "Romero de Pedraza leaked into Diego de Vargas offspring!"

        # v35.0 250-Doc Biblical Research Harvester & mod58 Gap-Fill Bridge Assertions
        bib_cat_path = Path(__file__).resolve().parent.parent / "data" / "biblical_research_catalog.json"
        assert bib_cat_path.exists(), "Missing data/biblical_research_catalog.json"
        bib_cat = json.loads(bib_cat_path.read_text(encoding="utf-8"))
        assert bib_cat.get("max_docs") == 250, f"Expected max_docs == 250, got {bib_cat.get('max_docs')}"
        bib_docs = bib_cat.get("documents", [])
        assert 1 <= len(bib_docs) <= 250, f"Biblical harvested doc count out of bounds: {len(bib_docs)}"
        for dk in (
            "biblical_ane",
            "second_temple_exilarchs",
            "classical_levant_phoenicia",
            "preislamic_arabia_ethiopia",
            "byzantine_caucasus",
            "european_steppe_bridges",
            "sahel_west_north_africa",
            "india_south_asia",
            "east_southeast_asia",
            "americas_pacific_origins",
        ):
            assert bib_cat.get("by_domain", {}).get(dk, 0) > 0, f"Missing harvested docs for biblical domain {dk}"
        overlap = {d.get("identifier") for d in bib_docs} & {d.get("identifier") for d in cat_docs}
        assert not overlap, f"Duplicate IA identifiers across surname and biblical catalogs: {overlap}"

        assert "gap58_mita_mushki_midas" not in {p["id"] for p in rec_by_id["aklr_neo_11_sargon_ii_722_705_bce"]["parents"]}, "Mita leaked into Sargon II parents!"
        assert "gap58_romanos_iv_diogenes" not in {p["id"] for p in rec_by_id["mon_rom_alexios1"]["parents"]}, "Romanos IV leaked into Alexios I parents!"
        assert "gap58_tunka_manin_ghana" not in {p["id"] for p in rec_by_id["af_sundiata"]["parents"]}, "Tunka Manin leaked into Sundiata parents!"
        assert "gap58_tunka_manin_ghana" in {p["id"] for p in rec_by_id["af_sundiata"]["predecessors"]}, "Tunka Manin missing from Sundiata predecessors!"

        # v35.1 Harvest-Mined mod59 Isolation Assertions
        assert "bib59_tabinshwehti_toungoo" not in {p["id"] for p in rec_by_id["bur8_bayinnaung"]["parents"]}, "Tabinshwehti leaked into Bayinnaung parents!"
        assert "bib59_tabinshwehti_toungoo" in {p["id"] for p in rec_by_id["bur8_bayinnaung"]["predecessors"]}, "Tabinshwehti missing from Bayinnaung predecessors!"
        assert "bib59_merah_silu_pasai" not in {p["id"] for p in rec_by_id["sea_java_raden_wijaya"]["parents"]}, "Merah Silu leaked into Raden Wijaya parents!"

        # v35.2 Wave 2 Unmined-Books Harvest & Collateral Upgrade Assertions
        for upg_id in (
            "eur9_godfrey_bouillon",
            "liv10_willem_alexander_2026",
            "jk_jimmu",
            "w2_ahithophel",
            "cls_tyre_royal_line",
            "isl10_najm_ad_din_ayyub",
            "roy11_tsar_simeon1_bulgaria",
            "grk_chaos_gaia",
            "mes_apsu_tiamat",
            "mit7_kirta_parshatatar",
            "eur_ymir_borr",
            "chn_pangu",
            "anc11_evagoras_cyprus",
            "unb_grk_thales",
            "cls9_gelon_hiero1",
            "cb_luke3_complete_chain",
        ):
            mode = rec_by_id[upg_id].get("adam_path_mode")
            assert mode in {"directed_lineage", "directed_historical"}, f"Expected directed upgrade on {upg_id}, got {mode}: {rec_by_id[upg_id].get('lineage_path_from_adam')}"

        # v35.4 100.00% Non-source_meta Directed Forward Adamic Coverage Assertion
        remaining_collateral = [r["id"] for r in jsonl_rows if r.get("adam_path_mode") in ("collateral_predecessor", "collateral_other")]
        assert not remaining_collateral, f"Expected 0 remaining collateral nodes in v35.4, found {len(remaining_collateral)}: {remaining_collateral[:10]}"

        print(
            f"\nREPORTS VERIFIED OK: PDF ({manifest['pdf_pages']}p, {manifest['files']['pdf']['human_size']}), "
            f"Markdown ({md_entries:,}), CSV ({csv_rows:,}), JSONL ({len(jsonl_rows):,}), "
            f"Research Catalog ({len(cat_docs)}/125 docs), Biblical Catalog ({len(bib_docs)}/250 docs) + V35.5 100-PIN & 100%-DIRECTED REGRESSION SUITE OK"
        )


if __name__ == "__main__":
    main()
