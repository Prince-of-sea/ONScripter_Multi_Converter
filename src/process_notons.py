#!/usr/bin/env python3
from pathlib import Path

import notons2ons


def get_titledict():
    d = {}
    # ここにタイトル追加 - ブランドABC/あいうえお読み順(どっち表記かは批評空間基準で)、発売日順
    d['[AcaciaSoft]夏めろ'] = notons2ons.SHS2ONS_AcaciaSoft_Natsumero.title_info()
    d['[ACTRESS]虹を見つけたら教えて。'] = notons2ons.ACTGS2ONS_Actress_Nijimite.title_info()
    d['[CHARON]掴め、人生の右打ち!GOGO全回転 嵐を呼ぶ!炎のパチンカスロード'] = notons2ons.TYRANO2ONS_CHARON_Pachi.title_info()
    d['[CUFFS]ワンコとリリー (パッケージ版不可)'] = notons2ons.KIRIKIRI2ONS_CUFFS_wankor.title_info()
    d['[etude]巫女舞 ～ただ一つの願い～'] = notons2ons.ARCX2ONS_etude_miko.title_info()
    d['[FrontWing]魔界天使ジブリール (Vista対応版)'] = notons2ons.QLIE2ONS_fw_djib.title_info()
    d['[Liar-soft]SEVEN-BRIDGE'] = notons2ons.RSC2ONS_Liar_SB.title_info()
    d['[Meteor]Clover Point'] = notons2ons.AVC2ONS_meteor_clp.title_info()
    d['[minori]はるのあしおと'] = notons2ons.HARU2ONS.HARU2ONS.title_info()
    d['[MOONSTONE]何処へ行くの、あの日'] = notons2ons.Mage2ONS.title_info()
    d['[Moviendo]処女回路'] = notons2ons.KIRIKIRI2ONS_Moviendo_otomec.title_info()
    d['[Noesis]ラブesエム'] = notons2ons.IGS2ONS_Noesis_loveesm.title_info()
    d['[PerpleSoftware] 夏色小町'] = notons2ons.Ariga2ONS.title_info()
    d['[raiL-soft]霞外籠逗留記'] = notons2ons.RSC2ONS_raiL_kagerou.title_info()
    d['[Sugar pot]ツクモノツキ / 恋する少女と想いのキセキ'] = notons2ons.AOS2ONS_sugapo_tsukumo.title_info()
    d['[Supplement Time]未来のキミと、すべての歌に―'] = notons2ons.KIRIKIRI2ONS_ST_miku.title_info()
    d['[Supplement Time]鈴が歌う、未来の音色'] = notons2ons.KIRIKIRI2ONS_ST_miku2.title_info()
    d['[UNiSONSHIFT]こもれびに揺れる魂のこえ'] = notons2ons.SAS2ONS_UNiSONSHIFT_komorebi.title_info()
    d['[ZERO]いたいけな彼女'] = notons2ons.RLV2ONS_ZERO_itaike.title_info()
    d['[アパタイト]祖母シリーズ汎用 (2017〜2020)'] = notons2ons.KIRIKIRI2ONS_APTIT_sobo.title_info()
    d['[アパタイト]祖母シリーズHD汎用 (2021～2022)'] = notons2ons.KIRIKIRI2ONS_APTIT_soboHD.title_info()
    d['[いつものところ]Kanoso ～思い出を壊す物語～'] = notons2ons.SC32ONS_itsumono_kanoso.title_info()
    d['[ケロQ]終ノ空'] = notons2ons.DIR2ONS_KeroQ_FinalSky.title_info()
    d['[コットンソフト]レコンキスタ'] = notons2ons.Kureha2ONS.title_info()
    d['[コンプリーツ]ママとの甘い性活II'] = notons2ons.KIRIKIRI2ONS_COMP_mama2.title_info()
    d['[ステージ☆なな]冬のポラリス'] = notons2ons.MJO2ONS_NANA_Polaris.title_info()
    d['[林組]ハヤシ迷作劇場'] = notons2ons.Lina2ONS.title_info()
    d['[羊おじさん倶楽部]魔女魔少魔法魔'] = notons2ons.KIRIKIRI2ONS_unclesheep_mgirlm.title_info()
    d['[夜のひつじ]孤独に効く百合'] = notons2ons.KIRIKIRI2ONS_yorunohitsuji_kodoyuri.title_info()
    d['[るび様を崇める会]ご主人様、セイラに夢みたいないちゃラブご奉仕させていただけますか'] = notons2ons.TYRANO2ONS_Rubisama_seilove.title_info()

    return d


def pre_convert(values: dict, values_ex: dict, pre_converted_dir: Path):

    match values['title_setting']:
        # ここにタイトル追加 - 上のやつと順番合わせたほうが良いかも
        case '[AcaciaSoft]夏めろ': notons2ons.SHS2ONS_AcaciaSoft_Natsumero.main(values, values_ex, pre_converted_dir)
        case '[ACTRESS]虹を見つけたら教えて。': notons2ons.ACTGS2ONS_Actress_Nijimite.main(values, values_ex, pre_converted_dir)
        case '[CHARON]掴め、人生の右打ち!GOGO全回転 嵐を呼ぶ!炎のパチンカスロード': notons2ons.TYRANO2ONS_CHARON_Pachi.main(values, values_ex, pre_converted_dir)
        case '[CUFFS]ワンコとリリー (パッケージ版不可)': notons2ons.KIRIKIRI2ONS_CUFFS_wankor.main(values, values_ex, pre_converted_dir)
        case '[etude]巫女舞 ～ただ一つの願い～': notons2ons.ARCX2ONS_etude_miko.main(values, values_ex, pre_converted_dir)
        case '[FrontWing]魔界天使ジブリール (Vista対応版)': notons2ons.QLIE2ONS_fw_djib.main(values, values_ex, pre_converted_dir)
        case '[Liar-soft]SEVEN-BRIDGE': notons2ons.RSC2ONS_Liar_SB.main(values, values_ex, pre_converted_dir)
        case '[Meteor]Clover Point': notons2ons.AVC2ONS_meteor_clp.main(values, values_ex, pre_converted_dir)
        case '[minori]はるのあしおと': notons2ons.HARU2ONS.HARU2ONS.main(values, values_ex, pre_converted_dir)
        case '[MOONSTONE]何処へ行くの、あの日': notons2ons.Mage2ONS.main(values, values_ex, pre_converted_dir)
        case '[Moviendo]処女回路': notons2ons.KIRIKIRI2ONS_Moviendo_otomec.main(values, values_ex, pre_converted_dir)
        case '[PerpleSoftware] 夏色小町': notons2ons.Ariga2ONS.main(values, values_ex, pre_converted_dir)
        case '[Sugar pot]ツクモノツキ / 恋する少女と想いのキセキ': notons2ons.AOS2ONS_sugapo_tsukumo.main(values, values_ex, pre_converted_dir)
        case '[Noesis]ラブesエム': notons2ons.IGS2ONS_Noesis_loveesm.main(values, values_ex, pre_converted_dir)
        case '[raiL-soft]霞外籠逗留記': notons2ons.RSC2ONS_raiL_kagerou.main(values, values_ex, pre_converted_dir)
        case '[Supplement Time]未来のキミと、すべての歌に―': notons2ons.KIRIKIRI2ONS_ST_miku.main(values, values_ex, pre_converted_dir)
        case '[Supplement Time]鈴が歌う、未来の音色': notons2ons.KIRIKIRI2ONS_ST_miku2.main(values, values_ex, pre_converted_dir)
        case '[UNiSONSHIFT]こもれびに揺れる魂のこえ': notons2ons.SAS2ONS_UNiSONSHIFT_komorebi.main(values, values_ex, pre_converted_dir)
        case '[ZERO]いたいけな彼女': notons2ons.RLV2ONS_ZERO_itaike.main(values, values_ex, pre_converted_dir)
        case '[アパタイト]祖母シリーズ汎用 (2017〜2020)': notons2ons.KIRIKIRI2ONS_APTIT_sobo.main(values, values_ex, pre_converted_dir)
        case '[アパタイト]祖母シリーズHD汎用 (2021～2022)': notons2ons.KIRIKIRI2ONS_APTIT_soboHD.main(values, values_ex, pre_converted_dir)
        case '[いつものところ]Kanoso ～思い出を壊す物語～': notons2ons.SC32ONS_itsumono_kanoso.main(values, values_ex, pre_converted_dir)
        case '[ケロQ]終ノ空': notons2ons.DIR2ONS_KeroQ_FinalSky.main(values, values_ex, pre_converted_dir)
        case '[コットンソフト]レコンキスタ': notons2ons.Kureha2ONS.main(values, values_ex, pre_converted_dir)
        case '[コンプリーツ]ママとの甘い性活II': notons2ons.KIRIKIRI2ONS_COMP_mama2.main(values, values_ex, pre_converted_dir)
        case '[ステージ☆なな]冬のポラリス': notons2ons.MJO2ONS_NANA_Polaris.main(values, values_ex, pre_converted_dir)
        case '[林組]ハヤシ迷作劇場': notons2ons.Lina2ONS.main(values, values_ex, pre_converted_dir)
        case '[羊おじさん倶楽部]魔女魔少魔法魔': notons2ons.KIRIKIRI2ONS_unclesheep_mgirlm.main(values, values_ex, pre_converted_dir)
        case '[夜のひつじ]孤独に効く百合': notons2ons.KIRIKIRI2ONS_yorunohitsuji_kodoyuri.main(values, values_ex, pre_converted_dir)
        case '[るび様を崇める会]ご主人様、セイラに夢みたいないちゃラブご奉仕させていただけますか': notons2ons.TYRANO2ONS_Rubisama_seilove.main(values, values_ex, pre_converted_dir)
        case _: raise ValueError('title_setting error.')

    return
