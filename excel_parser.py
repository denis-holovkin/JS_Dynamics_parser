import io
import openpyxl
from helper_functions import get_result_template

def parse_excel_content(content: bytes, declaration: dict) -> dict:
    wb = openpyxl.load_workbook(filename=io.BytesIO(content), data_only=True)
    sheet = wb.active
    result_template = get_result_template()

    result_template['record_id'] = (f"{declaration['name'].split(' ')[0].lower()}-"
                                    f"{declaration['name'].split(' ')[1].lower()}-{declaration['year']}")

    result_template['source']['main_info']['emri'] = declaration['name']
    result_template['source']['main_info']['institucioni'] = declaration['institution']
    result_template['source']['main_info']['pozita'] = declaration['position']
    result_template['source']['main_info']['viti_i_deklarimit'] = declaration['year']
    result_template['source']['main_info']['lloji_i_deklarimit'] = declaration['declarationType']

    result_template['source']['declaration_file'] = f"{declaration['name'].replace(' ', '-')}.xlsx"

    result_template['te_dhenat_personale']['emri'] = sheet.cell(row=1, column=1).value
    result_template['te_dhenat_personale']['mbiemri'] = sheet.cell(row=1, column=3).value
    result_template['te_dhenat_personale']['funksioni'] = sheet.cell(row=2, column=1).value
    result_template['te_dhenat_personale']['institucioni'] = sheet.cell(row=3, column=1).value
    result_template['te_dhenat_personale']['adresa_e_institucionit'] = sheet.cell(row=4, column=1).value
    result_template['te_dhenat_personale']['njesia_organizative'] = sheet.cell(row=5, column=1).value
    result_template['te_dhenat_personale']['data_e_emerimit'] = sheet.cell(row=5, column=3).value

    current_section = None
    skip_row = False
    for row in sheet.iter_rows(values_only=True):
        if not row or all(cell is None for cell in row):
            continue
        elif skip_row:
            skip_row = False
            continue

        first_cell = str(row[0]).strip() if row[0] is not None else ""
        if first_cell == 'Nuk ka të dhëna':
            continue

        if first_cell == 'TË DHËNAT E ZYRTARIT TË LARTË PUBLIK':
            current_section = 'te_dhenat_zyrtarit_te_larte_public'
            skip_row = True
            continue
        elif first_cell == ('FUNKSIONET OSE AKTIVITETET E TJERA QË I KRYEN ZYRTARI '
                            'I LARTË PUBLIK, KRAHAS FUNKSIONIT ZYRTAR'):
            current_section = 'funksionet_ose_aktivitetet_e_tjera'
            skip_row = True
            continue
        elif first_cell == 'PASURITË E PALUAJTSHME':
            current_section = 'pasurite_e_paluajtshme'
            skip_row = True
            continue
        elif first_cell == 'PASURITË E LUAJTSHME, MBI TREMIJË ( 3,000.00) EURO':
            current_section = 'pasurite_e_luajtshme_mbi_3000_eur'
            skip_row = True
            continue
        elif first_cell == 'ZOTËRIMI I AKSIONEVE NË SHOQËRI TREGTARE':
            current_section = 'zoterimi_i_aksioneve_ne_shoqeri_tregtare'
            skip_row = True
            continue
        elif first_cell == 'ZOTËRIMI I AKSIONEVE NË OJQ':
            current_section = 'zoterimi_i_aksioneve_ne_ojq'
            skip_row = True
            continue
        elif first_cell == 'POSEDIMI I LETRAVE ME VLERË':
            current_section = 'posedimi_i_letrave_me_vlere'
            skip_row = True
            continue
        elif first_cell == 'POSEDIMI I KRIPTOVALUTËS':
            current_section = 'posedimi_i_kriptovalutes'
            skip_row = True
            continue
        elif first_cell == ('PARA TË GATSHME NË LLOGARI RRJEDHËSE, NË DEPOZITA DHE '
                            'NË HUADHËNIE NË EURO OSE NË VALUTA TJERA TË HUAJA'):
            current_section = 'para_te_gatshme'
            skip_row = True
            continue
        elif first_cell == 'TË DREJTAT DHE DETYRIMET FINANCIARE NDAJ PERSONAVE JURIDIK DHE FIZIK':
            current_section = 'te_drejtat_dhe_detyrimet_financiare'
            skip_row = True
            continue
        elif first_cell == 'DONACIONET NË PARTI POLITIKE':
            current_section = 'donacionet_ne_parti_politike'
            skip_row = True
            continue
        elif first_cell == 'DONACIONET DHE SHPENZIMET':
            current_section = 'donacionet_dhe_shpenzimet'
            skip_row = True
            continue
        elif first_cell == 'TË ARDHURAT VJETORE PERSONALE DHE FAMILJARE':
            current_section = 'te_ardhurat_vjetore_personale_familjare'
            skip_row = True
            continue
        elif first_cell == 'TË DHËNA TË TJERA':
            current_section = 'te_dhena_te_tjera'
            continue

        if current_section == 'te_dhenat_zyrtarit_te_larte_public':
            result_template[current_section].append({
                "nr": row[0],
                "emri_i_institucionit": row[1],
                "adresa_e_institucionit": row[2],
                "njesia_organizative": row[3],
                "funksioni": row[4],
                "data_e_emerimit": row[5],
                "data_e_shkarkimit": row[6]
            })
        elif current_section == 'funksionet_ose_aktivitetet_e_tjera':
            result_template[current_section].append({
                'nr': row[0],
                'emri_i_institucionit': row[1],
                'adresa_e_institucionit': row[2],
                'njesia_organizative': row[3],
                'funksioni': row[4],
                'data_e_emerimit': row[5],
                'data_e_shkarkimit': row[6]
            })
        elif current_section == 'pasurite_e_paluajtshme':
            result_template[current_section].append({
                "nr": row[0],
                "lloji_i_pasurise": row[1],
                "siperfaqja": row[2],
                "prejardhja_e_pasurise": row[3],
                "origjina_menyra_e_blerjes": row[4],
                "viti_i_perfitimit": row[5],
                "vlera_eur": row[6].split(' ')[0] if row[6] else None,
                "pronesia": row[7]
            })
        elif current_section == 'pasurite_e_luajtshme_mbi_3000_eur':
            result_template[current_section].append({
                'nr': row[0],
                'lloji_i_pasurise': row[1],
                'prejardhja_e_pasurise': row[2],
                'origjina_menyra_e_blerjes': row[3],
                'pjese_te_vecanta': row[4],
                'viti_i_perfitimit': row[5],
                'vlera_eur': row[6].split(' ')[0] if row[6] else None,
                'pronesia': row[7]
            })
        elif current_section == 'zoterimi_i_aksioneve_ne_shoqeri_tregtare':
            result_template[current_section].append({
                'nr': row[0],
                'lloji_i_shoqerise_tregtare': row[1],
                'emri_i_shoqerise_tregtare': row[2],
                'perqindja_e_aksioneve': row[3],
                'vlera_eur': row[4].split(' ')[0] if row[4] else None,
                'data_e_regjistrimit': row[5],
                'data_e_perfitimit_te_aksioneve': row[6],
                'aksionet': row[0]
            })
        elif current_section == 'zoterimi_i_aksioneve_ne_ojq':
            result_template[current_section].append({
                'nr': row[0],
                'lloji_i_shoqerise_tregtare': row[1],
                'emri_i_shoqerise_tregtare': row[2],
                'perqindja_e_aksioneve': row[3],
                'vlera_eur': row[4].split(' ')[0] if row[4] else None,
                'data_e_regjistrimit': row[5],
                'data_e_perfitimit_te_aksioneve': row[6],
                'aksionet': row[0]
            })
        elif current_section == 'posedimi_i_letrave_me_vlere':
            result_template[current_section].append({
                'nr': row[0],
                'letra_me_vlere': row[1],
                'vlera_e_letres_eur': row[2].split(' ')[0] if row[2] else None,
                'burimi': row[3],
                'data_e_pranimit': row[4],
                'letra': row[5]
            })
        elif current_section == 'posedimi_i_kriptovalutes':
            result_template[current_section].append({
                'nr': row[0],
                'emri_i_kriptovalutes': row[1],
                'vlera_e_tanishme_eur': row[2].split(' ')[0] if row[2] else None,
                'vlera_e_blerjes_eur': row[3].split(' ')[0] if row[3] else None,
                'sasia': row[4],
                'prejardhja': row[5],
                'data_e_pranimit': row[6],
                'letra': row[7]
            })
        elif current_section == 'para_te_gatshme':
            result_template[current_section].append({
                "nr": row[0],
                "bank_cash": row[1],
                "emri_i_institucionit": row[2],
                "vendi": row[3],
                "vlera_eur": row[4].split(' ')[0] if row[4] else None,
                "prejardhja": row[5],
                "lloji_i_llogarise": row[6],
                "pronesia": row[7]
            })
        elif current_section == 'te_drejtat_dhe_detyrimet_financiare':
            result_template[current_section].append({
                'nr': row[0],
                'kreditor': row[1],
                'debitor': row[2],
                'qelimi_i_detyrimit_financiar': row[3],
                'data_e_filimit': row[4],
                'data_e_mbarimit': row[5],
                'kohezgjatja': row[6],
                'vlere_fillestare': row[7],
                'vlera_e_mbetue': row[8],
                'shuma_totale_e_kredise': row[9],
                'detyrimet': row[10]
            })
        elif current_section == 'donacionet_ne_parti_politike':
            result_template[current_section].append({
                'nr': row[0],
                'lloji_i_donacionit': row[1],
                'parti_politike': row[2],
                'vlera_eur': row[3].split(' ')[0] if row[3] else None,
                'emertimi': row[4].split(' ')[0] if row[4] else None,
                'data': row[5],
                'qulimi': row[6],
                'pronesia': row[7]
            })
        elif current_section == 'donacionet_dhe_shpenzimet':
            result_template[current_section].append({
                'nr': row[0],
                'lloji_i_donacionit': row[1],
                'vlera_eur': row[2].split(' ')[0] if row[2] else None,
                'emertimi': row[3].split(' ')[0] if row[3] else None,
                'data': row[4],
                'qulimi': row[5],
                'pronesia': row[6]
            })
        elif current_section == 'te_ardhurat_vjetore_personale_familjare':
            result_template[current_section].append({
                "nr": row[0],
                "pronesia": row[1],
                "lloji_i_te_hyrave": row[2],
                "burimi": row[3],
                "vendi": row[4],
                "banka": row[5],
                "shuma_eur": row[6].split(' ')[0] if row[6] else None,
                "shenim": row[7]
            })
        elif current_section == 'te_dhena_te_tjera':
            result_template[current_section].append(row[0])

    return result_template