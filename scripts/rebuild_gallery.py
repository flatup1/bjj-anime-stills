"""Rebuild the local media gallery without modifying source media."""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
import argparse, json, subprocess, html, urllib.parse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--media-root', type=Path, default=Path('/Volumes/MY PASSPORT'))
parser.add_argument('--check-only', action='store_true')
args = parser.parse_args()
base = Path(__file__).resolve().parent.parent
records = json.loads((base/'catalog/media.json').read_text())
for record in records:
    relative = Path(record.pop('source_relative'))
    if relative.is_absolute() or '..' in relative.parts:
        raise SystemExit(f'Invalid source path: {relative}')
    record['path'] = str(args.media_root/relative)
missing = [r['path'] for r in records if not Path(r['path']).is_file()]
if missing:
    raise SystemExit('Source media missing. Connect PASSPORT or use --media-root:\n' + '\n'.join(missing))
if args.check_only:
    print(f'{len(records)} source files available.')
    raise SystemExit(0)
out = base/'outputs'/'寝技の素材一覧'
out.mkdir(parents=True, exist_ok=True)
(out/'プレビュー').mkdir(exist_ok=True)
for r in records:
 i=r['id']
 p=Path(r['path']);folder=out/r['group'];folder.mkdir(exist_ok=True)
 link=folder/p.name
 if link.is_symlink() and link.readlink()!=p:link.unlink()
 if not link.is_symlink():
  if link.exists():raise SystemExit(f'Refusing to replace a non-symlink: {link}')
  link.symlink_to(p)
 r['link']=str(link.relative_to(out));r['size']=p.stat().st_size
 thumb=out/'プレビュー'/f'{i:02}.jpg';r['preview']=str(thumb.relative_to(out))
 if r['kind']!='画像':
  probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration:stream=width,height','-of','json',str(p)]))
  r['duration']=round(float(probe['format']['duration']),1)
  cmd=['ffmpeg','-v','error','-threads','1','-ss',str(r['sec']),'-i',str(p),'-frames:v','1','-vf','scale=640:480:force_original_aspect_ratio=decrease','-threads','1','-y',str(thumb)]
  subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=30)
 else:
  im=ImageOps.exif_transpose(Image.open(p)).convert('RGB');im.thumbnail((640,480));im.save(thumb)
 r['id']=i
(out/'素材一覧.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
e=html.escape
parts=['<!doctype html><html lang="ja"><meta charset="utf-8"><title>寝技の素材一覧</title><style>body{font:16px -apple-system,sans-serif;background:#f4f5f7;color:#152028;margin:30px auto;max-width:1150px;padding:0 20px}h1{font-size:28px}section{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}article{background:white;border-radius:12px;padding:16px;overflow-wrap:anywhere}img{width:100%;height:220px;object-fit:contain;background:#171c20}a{color:#056888}small{color:#58646c}p{line-height:1.6}</style><h1>柔術・寝技の素材一覧</h1><p>動画12本、写真・静止画11枚、解説アニメ2本。原本はMY PASSPORT上にあります。リンクを使う際はドライブを接続してください。</p><p>「外国人ゲスト」は既存ファイル名の表記です。既存の素材リストも外見からの推測としており、国籍は確認できていません。場面は静止画で確認しました。秒数は確認しやすい位置の目安です。</p>']
last=None
for r in records:
 if last!=r['group']:
  if last:parts.append('</section>')
  parts.append('<h2>'+e(r['group'][3:])+'</h2><section>');last=r['group']
 href=urllib.parse.quote(r['link'])
 parts.append(f'<article><a href="{href}"><img src="{urllib.parse.quote(r["preview"])}"></a><h3>{r["id"]:02} {e(r["title"])}</h3><p>{e(r["note"])}</p><p><a href="{href}">原本を開く</a>　'+(f'{r["duration"]}秒' if 'duration' in r else '')+f'</p><small>{e(Path(r["path"]).name)}</small></article>')
parts.append('</section></html>')
(out/'一覧.html').write_text(''.join(parts))
lines=['柔術・寝技の素材一覧','原本はMY PASSPORT。収録：動画12本、写真・静止画11枚、解説アニメ2本。','「外国人ゲスト」は既存名。国籍は未確認。','']
for r in records:lines +=[f'{r["id"]:02} {r["title"]}',r['note'],r['path'],'']
(out/'素材の場所.txt').write_text('\n'.join(lines))
font=ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc',18)
chosen=[0,1,2,3,4,5,12,23,24]
canvas=Image.new('RGB',(1200,900),'#f4f5f7');d=ImageDraw.Draw(canvas)
for j,idx in enumerate(chosen):
 r=records[idx];im=Image.open(out/r['preview']);im.thumbnail((384,250));x=(j%3)*400;y=(j//3)*300
 canvas.paste(im,(x+(400-im.width)//2,y+(250-im.height)//2))
 d.text((x+10,y+260),f'{r["id"]:02} {r["title"]}',font=font,fill='#152028')
canvas.save(out/'候補プレビュー.jpg',quality=90)
print(json.dumps({'count':len(records),'output':str(out),'videos':[(r['title'],r.get('duration')) for r in records if 'duration'in r]},ensure_ascii=False,indent=2))
