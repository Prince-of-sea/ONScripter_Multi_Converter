#!/usr/bin/env python3
from pathlib import Path
from PIL import Image
import concurrent.futures
import glob, os, re

# めんどいので昔作ったソースできるだけ使いまわしてます
# 記法滅茶苦茶だけど多分動くからゆるして


def title_info():
	return {
		'brand': 'コンプリーツ',
		'date': 20170721,
		'title': 'ママとの甘い性活II',
		'cli_arg': 'comp_mama2',
		'requiredsoft': [],
		'is_4:3': bool(not r'<ONS_RESOLUTION_CHECK_DISABLED>' in default_txt()),
		'program_name': ['Complets'],#一覧取得用
		'exe_name': ['MS2'],
		
		'version': [
			'ママとの甘い性活II FANZA DL版(cveaa_0038)',
		],

		'notes': [
			'コンフィグは音量調整のみ',
			'鑑賞モード未実装',
			'ゲーム内選択肢も簡略化',
			'立ち絵は一切動きません',
			'画面下ボタン全て未実装',
		]
	}


def extract_resource(values: dict, values_ex: dict, pre_converted_dir: Path):
	from utils import extract_archive_garbro # type: ignore

	num_workers = values_ex['num_workers']
	input_dir = values['input_dir']

	with concurrent.futures.ThreadPoolExecutor(max_workers=num_workers) as executor:
		futures = []

		for xp3_name in ['bgm','core','data','grp','se','voice']:
			p = Path(input_dir / Path(xp3_name + '.xp3'))
			e = Path(pre_converted_dir / xp3_name)

			#なければ強制エラー
			if not p.exists(): raise FileNotFoundError('{}が見つかりません'.format(str(p.name)))

			futures.append(executor.submit(extract_archive_garbro, p, e))
		
		concurrent.futures.as_completed(futures)

	return


#--------------------def--------------------
def default_txt():
	s = ''';$V2000G200S1280,720L10000
*define

caption "ママとの甘い性活II for ONScripter"
pretextgosub *name_text

rmenu "セーブ",save,"ロード",load,"スキップ",skip,"リセット",reset
transmode alpha
globalon
rubyon
saveon
nsa
windowback
humanz 10
defsub bg			;erasetextwindow用bg命令乗っ取り

;---------- NSC2ONS4PSP強制変換機能ここから ----------
; 以下の文字列を認識すると、解像度に関わらず
; ONScripter_Multi_Converterの変換が可能になります
; PSP変換時でも座標ズレが発生しないようにしてください
; 
; <ONS_RESOLUTION_CHECK_DISABLED>
; 
;---------- NSC2ONS4PSP強制変換機能ここまで ----------

effect 2,10,100
effect 3,10,1000
;<<-EFFECT->>

game
;----------------------------------------
*bg
erasetextwindow 1
getparam $90,%90
if $90=="white" _bg white,%90
if $90=="black" _bg black,%90
if $90!="white" if $90!="black" _bg $90,%90
return

;----------------------------------------
;***名前表示ウィンドウ - システムカスタマイズ***
*name_text
erasetextwindow 0

gettag $0,$1 ;[]の値（名前）を取得

if %199!=1 lsp 5,":s/28,28,0;#ffffff"+$0,50,470 ;名前の表示：文字幅28,高さ28,字間0
if %199==1 lsp 5,":s/15,15,0;#ffffff"+$0,50*480/960,470*480/960+3 ;名前の表示：文字幅30,高さ30,字間0
print 0
return
;----------------------------------------
*staff
	;エンディング(笑)
	bgm "bgm/BGM110.ogg"
	csp -1:vsp 12,0:print 2:bg "grp/parts/StaffRollBg1.png",3
	click
	_bg black,3
	bgmstop
	reset
;----------------------------------------
*start

;解像度が本来のものに一致しない場合PSP仕様へ
lsph 0,"grp/parts/logo.png"0,0
getspsize 0,%0,%1
if %0==1280 mov %199,0
if %0!=1280 mov %199,1

dwave 0,"voice/system/sys1a.ogg"
_bg "grp/parts/logo.png",3
click

_bg black,3
_bg "grp/parts/notice.png",3
click

*title

bclear
csp -1
_bg black,3

dwave 0,"voice/system/sys1g.ogg"
bgm "bgm/BGM01.ogg"

*title_menu
mov %198,1
if %199==1 mov %198,2

_bg "grp/parts/TitleBg.png",3

if %199==1 lsph 9,"grp/parts/MesWinNML.png",0*480/960,410*480/960+3:print 0
if %199==1 lsph 11,"grp/parts/MesWinBg.png",0*480/960,410*480/960+3:print 0
if %199==1 setwindow 80*480/960,500*480/960+3,33,4,15,15,2,2,20,0,1,"grp/parts/MesWinScreen.png",0*480/960,410*480/960+3

if %199!=1 lsph 9,"grp/parts/MesWinNML.png",0,410:print 0
if %199!=1 lsph 11,"grp/parts/MesWinBg.png",0,410:print 0
if %199!=1 setwindow 80,500,33,4,30,30,2,2,20,0,1,"grp/parts/MesWinScreen.png",0,410

lsp 30,":a/2,0,3;grp/parts/title_btn0.png",90/%198,344/%198
lsp 31,":a/2,0,3;grp/parts/title_btn1.png",90/%198,395/%198
lsp 32,":a/2,0,3;grp/parts/title_btn2.png",90/%198,446/%198
lsp 33,":a/2,0,3;grp/parts/title_btn3.png",90/%198,497/%198
lsp 34,":a/2,0,3;grp/parts/title_btn5.png",90/%198,548/%198
print 2

*title_loop
	bclear
	spbtn 30,30
	spbtn 31,31
	spbtn 32,32
	spbtn 33,33
	spbtn 34,34
	btnwait %140

	if %140==30 goto *startmode
	if %140==31 goto *loadmode
	if %140==32 goto *volmenu_GUI
	if %140==33 goto *extramode
	if %140==34 goto *endmode
	goto *title_loop
;----------------------------------------

*title_off
	bclear
	csp 30:csp 31:csp 32:csp 33:csp 34:print 1
	return

*endmode
	gosub *title_off
	_bg black,3
	end

*loadmode
	gosub *title_off
	systemcall load
	goto *title_menu

*extramode
	gosub *title_off
	_bg black,1
	if %199!=1 lsp 35,":s/30,30,0;#ffffff鑑賞モードは未対応です",475,345
	if %199==1 lsp 35,":s/15,15,0;#ffffff鑑賞モードは未対応です",237,172
	print 1
	click
	csp 35:print 1
	goto *title_menu

*startmode
	gosub *title_off
	vsp 9,1:vsp 11,1
	saveon
	bgmstop
	goto *Block1_1

;----------------------------------------
*volmenu_GUI
	;https://gist.github.com/Prince-of-sea/325b8ae6912ecf23316a71c3d008480c
	;文字/数字/スプライト/ボタン
	;全部130~149までを使ってます - 競合に注意
	gosub *title_off
	_bg black,1
	mov $149,":s/30,30,0;"
	if %199==1 mov $149,":s/15,15,0;"

	;バー文字列定義
	mov $130,"#FFFFFF#666666○――――――――――"
	mov $131,"#FFFFFF#666666―○―――――――――"
	mov $132,"#FFFFFF#666666――○――――――――"
	mov $133,"#FFFFFF#666666―――○―――――――"
	mov $134,"#FFFFFF#666666――――○――――――"
	mov $135,"#FFFFFF#666666―――――○―――――"
	mov $136,"#FFFFFF#666666――――――○――――"
	mov $137,"#FFFFFF#666666―――――――○―――"
	mov $138,"#FFFFFF#666666――――――――○――"
	mov $139,"#FFFFFF#666666―――――――――○―"
	mov $140,"#FFFFFF#666666――――――――――○"

*volmenu_loop
	;取得
	getbgmvol   %130
	getsevol    %131
	getvoicevol %132

	;文字列変換
	itoa2 $141,%130
	itoa2 $142,%131
	itoa2 $143,%132

	;バー代入
	if %130==  0 mov $146,$130
	if %130== 10 mov $146,$131
	if %130== 20 mov $146,$132
	if %130== 30 mov $146,$133
	if %130== 40 mov $146,$134
	if %130== 50 mov $146,$135
	if %130== 60 mov $146,$136
	if %130== 70 mov $146,$137
	if %130== 80 mov $146,$138
	if %130== 90 mov $146,$139
	if %130==100 mov $146,$140
	if %131==  0 mov $147,$130
	if %131== 10 mov $147,$131
	if %131== 20 mov $147,$132
	if %131== 30 mov $147,$133
	if %131== 40 mov $147,$134
	if %131== 50 mov $147,$135
	if %131== 60 mov $147,$136
	if %131== 70 mov $147,$137
	if %131== 80 mov $147,$138
	if %131== 90 mov $147,$139
	if %131==100 mov $147,$140
	if %132==  0 mov $148,$130
	if %132== 10 mov $148,$131
	if %132== 20 mov $148,$132
	if %132== 30 mov $148,$133
	if %132== 40 mov $148,$134
	if %132== 50 mov $148,$135
	if %132== 60 mov $148,$136
	if %132== 70 mov $148,$137
	if %132== 80 mov $148,$138
	if %132== 90 mov $148,$139
	if %132==100 mov $148,$140

	;画面作成
	lsp 130,$149+"#FFFFFF［Ｃｏｎｆｉｇ］",100/%198, 80/%198
	lsp 131,$149+"#FFFFFF#666666リセット",600/%198,560/%198
	lsp 132,$149+"#FFFFFF#666666戻る",    850/%198,560/%198

	lsp 135,$149+"#FFFFFFＢＧＭ",         200/%198,220/%198
	lsp 136,$149+"#FFFFFF#666666＜",      420/%198,220/%198
	lsp 137,$149+$146,                    480/%198,220/%198
	lsp 138,$149+"#FFFFFF#666666＞",      840/%198,220/%198
	lsp 139,$149+"#FFFFFF#666666"+$141,   920/%198,220/%198

	lsp 140,$149+"#FFFFFFＳＥ",           200/%198,320/%198
	lsp 141,$149+"#FFFFFF#666666＜",      420/%198,320/%198
	lsp 142,$149+$147,                    480/%198,320/%198
	lsp 143,$149+"#FFFFFF#666666＞",      840/%198,320/%198
	lsp 144,$149+"#FFFFFF#666666"+$142,   920/%198,320/%198

	lsp 145,$149+"#FFFFFFＶＯＩＣＥ",     200/%198,420/%198
	lsp 146,$149+"#FFFFFF#666666＜",      420/%198,420/%198
	lsp 147,$149+$148,                    480/%198,420/%198
	lsp 148,$149+"#FFFFFF#666666＞",      840/%198,420/%198
	lsp 149,$149+"#FFFFFF#666666"+$143,   920/%198,420/%198

	print 1

	;ボタン定義
	bclear
	spbtn 131,131
	spbtn 132,132
	spbtn 136,136
	spbtn 138,138
	spbtn 141,141
	spbtn 143,143
	spbtn 146,146
	spbtn 148,148

	;入力待ち
	btnwait %140

	if %140==131 bgmvol 100:sevol 100:voicevol 100
	if %140==132 goto *volmenu_end
	if %140==-1 goto *volmenu_end
	if %140==136 if %130!=  0 sub %130,10:bgmvol %130
	if %140==138 if %130!=100 add %130,10:bgmvol %130
	if %140==141 if %131!=  0 sub %131,10:sevol %131
	if %140==143 if %131!=100 add %131,10:sevol %131
	if %140==146 if %132!=  0 sub %132,10:voicevol %132
	if %140==148 if %132!=100 add %132,10:voicevol %132

goto *volmenu_loop

*volmenu_end
	bclear
	for %141=130 to 149
		csp %141
	next
	print 1
	goto *title_menu
;----------------------------------------
'''
	return s



def effect_edit(t,f,effect_list,effect_startnum):

	list_num=0
	if re.fullmatch(r'[0-9]+',t):#timeが数字のみ＝本処理

		for i, e in enumerate(effect_list,effect_startnum+1):#1からだと番号が競合する可能性あり
			if (e[0] == t) and (e[1] == f):
				list_num = i

		if not list_num:
			effect_list.append([t,f])
			list_num = len(effect_list)+effect_startnum

	return str(list_num),effect_list,effect_startnum

def str2var(s,i,str2var_dict,str2var_num):
	d=str2var_dict.get(s)

	if d:
		s2=d
	else:
		str2var_dict[s]=str2var_num[i]
		s2=str2var_num[i]
		str2var_num[i]+=1
	
	return s2,str2var_dict,str2var_num


def stand_name(aaa):
	aaa = aaa.replace('うっとり','uttori')
	aaa = aaa.replace('エプロン','apron')
	aaa = aaa.replace('ネグリジェ','negligee')
	aaa = aaa.replace('下着','shitagi')
	aaa = aaa.replace('不機嫌','hukigen')
	aaa = aaa.replace('喜び','yorokobi')
	aaa = aaa.replace('困る','komaru')
	aaa = aaa.replace('嬉しい','uresii')
	aaa = aaa.replace('小夜','sayo')
	aaa = aaa.replace('怒り','ikari')
	aaa = aaa.replace('悩む','nayamu')
	aaa = aaa.replace('悲しい','kanasii')
	aaa = aaa.replace('普通','hutsuu')
	aaa = aaa.replace('私服','shihuku')
	aaa = aaa.replace('服','huku')
	aaa = aaa.replace('裸','hadaka')
	aaa = aaa.replace('輝','hikaru')
	aaa = aaa.replace('近','chikai')
	aaa = aaa.replace('遠','tooi')
	aaa = aaa.replace('香織','kaori')

	return aaa

def gebg_name(bbb):
	bbb = bbb.replace('リビング','living')
	bbb = bbb.replace('主人公部屋','shuzinkou_room')
	bbb = bbb.replace('催眠教室','saimin')
	bbb = bbb.replace('夕','yuu')
	bbb = bbb.replace('夜','yoru')
	bbb = bbb.replace('寝室','shinsitsu')
	bbb = bbb.replace('昼','hiru')
	bbb = bbb.replace('空','sora')
	bbb = bbb.replace('自宅外観','zitaku')
	bbb = bbb.replace('風呂','huro')
	bbb = bbb.replace('本屋','honya')

	return bbb

def title_button(parts_dir, row):
	# NML/SELの全画面シートからボタン1個分を切り出し、横並びの2セル画像にする
	btn = Image.new('RGBA', (600, 32))
	for i, name in enumerate(['TitleNML', 'TitleSEL']):
		with Image.open(os.path.join(parts_dir, name + '.png')) as sheet:
			btn.paste(sheet.convert('RGBA').crop((90, 344+51*row, 390, 376+51*row)), (300*i, 0))
	btn.save(os.path.join(parts_dir, 'title_btn' + str(row) + '.png'))

def main(values: dict = {}, values_ex: dict = {}, pre_converted_dir: Path = Path.cwd()):

	#(マルチコンバータ利用時)自動展開
	if values: extract_resource(values, values_ex, pre_converted_dir)

	same_hierarchy = str(pre_converted_dir)
	#same_hierarchy = os.path.join(same_hierarchy,'ext')#debug

	scenario_dir = os.path.join(same_hierarchy,'data','snr')
	se_dir = os.path.join(same_hierarchy,'se')

	stand_dir = os.path.join(same_hierarchy,'grp','stand')
	#other_dir = os.path.join(same_hierarchy,'grp','other')
	parts_dir = os.path.join(same_hierarchy,'grp','parts')
	gebg_dir = os.path.join(same_hierarchy,'grp','gebg')
	#evcg_dir = os.path.join(same_hierarchy,'grp','evcg')

	effect_startnum=10
	effect_list=[]

	str2var_dict={}
	str2var_num=[50, 50, 1000]

	sel_dict={}

	#--------------------ファイル整理--------------------

	#音源リネーム
	for p in  glob.glob(os.path.join(se_dir, '*')) :
		p_num,str2var_dict,str2var_num = str2var((os.path.splitext(os.path.basename(p))[0]).lower(),1,str2var_dict,str2var_num)
		p2 = os.path.join(os.path.dirname(p), str(p_num)+os.path.splitext(p)[1])

		os.rename(p, p2)

	for p in  glob.glob(os.path.join(gebg_dir, '*')) :
		p_ren = gebg_name((os.path.splitext(os.path.basename(p))[0]).lower())
		p2 = os.path.join(os.path.dirname(p), str(p_ren)+os.path.splitext(p)[1])

		#0.txt側は.png固定で参照するのでbmpは変換しておく
		if p.lower().endswith('.bmp'):
			with Image.open(p) as img: img.save(os.path.splitext(p2)[0]+'.png')
			os.remove(p)

		else: os.rename(p, p2)

	for p in  glob.glob(os.path.join(stand_dir, '*')) :
		p_ren = stand_name((os.path.splitext(os.path.basename(p))[0]).lower())
		p2 = os.path.join(os.path.dirname(p), str(p_ren)+os.path.splitext(p)[1])

		os.rename(p, p2)

	#タイトル画面のボタン画像作成(Official Website/Webアンケートは使わない)
	with concurrent.futures.ThreadPoolExecutor() as executor:
		list(executor.map(lambda row: title_button(parts_dir, row), [0, 1, 2, 3, 5]))

	#--------------------0.txt作成--------------------
	txt = default_txt()

	pathlist = sorted(glob.glob(os.path.join(scenario_dir, 'general', '*.snr')))
	pathlist.extend(glob.glob(os.path.join(scenario_dir, '*.snr')))

	for snr_path in pathlist:

		#SHIFT_JISだと「～」が別の文字になり出力時に消えるのでcp932で読む
		with open(snr_path, encoding='cp932', errors='ignore') as f:
			#memo
			txt += '\n;--------------- '+ os.path.splitext(os.path.basename(snr_path))[0] +' ---------------\nend\n\n'
			txt = txt.replace('//', ';;;')

			for line in f:
				#最初にやっとくこと
				Block_line = re.match(r'\[(.+?)\]',line)
				jump_line = re.match(r'シナリオジャンプ\("([\-A-z0-9]+?)"\)',line)
				trans_line = re.match(r'トランジション\(([0-9]+?)\)',line)
				chrmsg_line = re.match(r'【(.+?)】(\((.+?)\))?(.+?)\n',line)
				BGM_line = re.match(r'音楽再生\("([\-A-z0-9]+?)"\)',line)
				set_line = re.match(r'(f\.[A-z]{2}[0-9]+) ?= ?"(.+)?";', line)
				sel_line = re.match(r'選択肢実行\(([0-9]+), ([0-9]+)\)', line)
				selset_line = re.match(r'選択肢登録\(([0-9]+), "(.+?)", "(.+?)"\)', line)
				tati_line = re.match(r'前景\(f\.(.+?), f\.(.+?)\+"(.+?)"\)', line)
				haikei_line = re.match(r'背景\("(.+?)"\)', line)
				seplay_line = re.match(r'(LOOP)?効果音再生\(([0-9]), "(.+?)"\)', line)

				if re.search('^\n', line):#空行
					#line = ''#行削除
					pass#そのまま放置

				elif re.match(r'\*', line):#nsc側でラベルと勘違いするの対策
					line = r';' + line#エラー防止の為コメントアウト

				elif re.match(r'　', line):
					line = line.replace('\n','') + '\\\n'

				elif re.match(r'リターン', line):
					line = 'return\n'

				elif re.match(r'ファンクションコール\(".+?キャラOUT"\)', line):
					line = 'vsp 12,0:print 2\n'

				elif selset_line:
					s,str2var_dict,str2var_num = str2var(selset_line[2].lower(),2,str2var_dict,str2var_num)
					sel_dict[selset_line[1]]= [selset_line[3],'*STR_'+str(s)]
					line = ';処理済\t;;'+line

				elif sel_line:
					sel = 'select '
					sd1 = sel_dict[ sel_line[1] ]
					sd2 = sel_dict[ sel_line[2] ]
					sel += '"'+sd1[0]+'",'+sd1[1]+',"'+sd2[0]+'",'+sd2[1]+'\n'
					line = sel

				elif set_line:
					if re.match(r'CC0[0-9]', (set_line[1][2:]) ) and set_line[2]:
						s,str2var_dict,str2var_num = str2var(set_line[1][2:].lower(),0,str2var_dict,str2var_num)
						line='mov $'+str(s)+',"'+stand_name(set_line[2])+'"\n'

				elif tati_line:
					s,str2var_dict,str2var_num = str2var(tati_line[2].lower(),0,str2var_dict,str2var_num)
					line='lsp 12,"grp\\stand\\"+$'+str(s)+'+"'+stand_name(tati_line[3])+'.png",0,0:print 2\n'

				elif seplay_line:
					s,str2var_dict,str2var_num = str2var(seplay_line[3].lower(),1,str2var_dict,str2var_num)
					#ch0は音声用(voicevolが効くのはch0のみ)なので効果音は1つ後ろへ
					line = ('dwave '+str(int(seplay_line[2])+1)+',"se\\'+str(s)+'.ogg"\n')

				elif Block_line:
					if re.match(r'\[([\-A-z0-9]+?)\]',line):
						line = '*'+str(Block_line[1]).replace('-','_') + '\n'
					else:
						s,str2var_dict,str2var_num = str2var(Block_line[1].lower(),2,str2var_dict,str2var_num)
						line = '*STR_'+str(s) + '\t;;'+Block_line[1]+'\n'


				elif jump_line:
					line = 'goto *'+str(jump_line[1]).replace('-','_') + '\n'

				elif trans_line:
					e,effect_list,effect_startnum = effect_edit(trans_line[1], 'fade',effect_list,effect_startnum)
					line = 'print '+ e + '\n'

				elif chrmsg_line:
					line = r'['+chrmsg_line[1]+r']'+chrmsg_line[4] + '\\\n'

					if (chrmsg_line[3]):
						line ='dwave 0,"voice\\'+chrmsg_line[3]+'.ogg"\n'+line

				elif haikei_line:#memo:その後のprint不要
					if haikei_line[1] =='BLACK':
						line='vsp 12,0:print 2:bg "black",3\n'
					elif re.match(r'EV',haikei_line[1]):
						line='vsp 12,0:print 2:bg "grp\\evcg\\'+haikei_line[1]+'.png",3\n'
					else:
						line='vsp 12,0:print 2:bg "grp\\gebg\\'+gebg_name(haikei_line[1])+'.png",3\n'

				elif BGM_line:
					line = 'bgm "bgm\\'+str(BGM_line[1])+ '.ogg"\n'


				else:#どれにも当てはまらない、よく分からない場合
					line = r';' + line#エラー防止の為コメントアウト
					#print(line)


				txt += line

	add0txt_effect = ''
	for i,e in enumerate(effect_list,effect_startnum+1):#エフェクト定義用の配列を命令文に&置換

		if e[1] == 'fade':
			add0txt_effect +='effect '+str(i)+',10,'+e[0]+'\n'

		#else:#今作フェードしか無いからこっち使わないんだよね
			#add0txt_effect +='effect '+str(i)+',18,'+e[0]+',"rule\\'+e[1]+'.png"\n'

	txt = txt.replace(r';<<-EFFECT->>', add0txt_effect)

	open(os.path.join(same_hierarchy,'0.txt'), 'w', encoding='cp932', errors='ignore').write(txt)


#事前に展開済みなら一応単体でも動作するようにしておく
if __name__ == "__main__":
	main()