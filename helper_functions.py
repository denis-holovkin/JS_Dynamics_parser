import random
from pathlib import Path

def create_file(file_name, directory):
    log_dir = Path(directory)
    log_dir.mkdir(parents=True, exist_ok=True)
    file_path = log_dir / file_name
    if file_path.exists():
        stem = file_path.stem
        suffix = file_path.suffix
        counter = 1
        while file_path.exists():
            file_path = log_dir / f"{stem}_{counter}{suffix}"
            counter += 1
    return file_path

def get_dynamic_useragent():
    platform_list = [
        ['"Windows"', 'Windows NT 6.1; Win64; x64"'], ['"Windows"', 'Windows NT 10.0; Win64; x64'],
        ['"Windows"', 'Windows NT 11.0; Win64; x64'], ['"macOS"', 'Macintosh; Intel Mac OS X 10_15_7'],
        ['"macOS"', 'Macintosh; Intel Mac OS X 11_3_1'], ['"macOS"', 'Macintosh; Intel Mac OS X 11_6'],
        ['"macOS"', 'Macintosh; Intel Mac OS X 13_3_1'], ['"macOS"', 'Macintosh; Intel Mac OS X 14'],
        ['"Linux"', 'X11; Linux x86_64', 'any'], ['"Linux"', 'X11; Ubuntu; Linux i686']]
    selected_platform = random.choice(platform_list)
    brow_version = random.randint(134, 147)
    bv1, bv2, bv3 = '0', random.randint(0, 4500), random.randint(0, 200)
    web_kit_ver = random.choice(['537.36', '591.2', '605.1.15', '616.16.14', '616.28.12', '617.34.9'])
    random_user_agent = f'Mozilla/5.0 ({selected_platform[1]}) AppleWebKit/{web_kit_ver} (KHTML, like Gecko) ' \
                        f'Chrome/{brow_version}.{bv1}.{bv2}.{bv3} Safari/{web_kit_ver}'
    return random_user_agent


def get_result_template():
    result = {
        "record_id": "",
        "source": {
            "main_info": {
                "emri": "",
                "institucioni": "",
                "pozita": "",
                "viti_i_deklarimit": "",
                "lloji_i_deklarimit": ""
            },
            "declaration_file": ""
        },
        "te_dhenat_personale": {
            "emri": "",
            "mbiemri": "",
            "funksioni": "",
            "institucioni": "",
            "adresa_e_institucionit": "",
            "njesia_organizative": "",
            "data_e_emerimit": ""
        },
        "te_dhenat_zyrtarit_te_larte_public": [],
        "funksionet_ose_aktivitetet_e_tjera": [],
        "pasurite_e_paluajtshme": [],
        "pasurite_e_luajtshme_mbi_3000_eur": [],
        "zoterimi_i_aksioneve_ne_shoqeri_tregtare": [],
        "zoterimi_i_aksioneve_ne_ojq": [],
        "posedimi_i_letrave_me_vlere": [],
        "posedimi_i_kriptovalutes": [],
        "para_te_gatshme": [],
        "te_drejtat_dhe_detyrimet_financiare": [],
        "donacionet_ne_parti_politike": [],
        "donacionet_dhe_shpenzimet": [],
        "te_ardhurat_vjetore_personale_familjare": [],
        "te_dhena_te_tjera": []
    }
    return result
