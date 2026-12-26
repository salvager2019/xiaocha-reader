#!/usr/bin/env python3
# 生成《小茶阅读使用说明》EPUB + PDF（内容一致，自制原创）
# 用法: PYTHONPATH=/tmp/pylibs python3 tools/make_manual.py
import html, os, zipfile

ROOT = os.path.join(os.path.dirname(__file__), "..", "www")
TITLE = "小茶阅读使用说明"
AUTHOR = "小茶软件说"
COPYRIGHT = "版权所有 © 小茶软件说"

# (章节名, [(类型, 文本)]) 类型: p=段落 li=条目 en=英文例句 tip=提示
SECTIONS = [
 ("欢迎使用小茶阅读", [
  ("p", "小茶阅读是一款离线英文阅读器。导入 EPUB、PDF 或 TXT 电子书后，单击英文单词即可查词，释义、发音、生词本、划线笔记、听书全部在本机完成，断网也能读。"),
  ("p", "书架上预置了两份说明文档：一份 EPUB 版、一份 PDF 版，内容相同，正好用来体验两种格式的阅读效果。读完可以删掉，不会再自动出现。"),
  ("en", "Reading a little every day will carry you further than reading a lot once a month."),
  ("p", "上面这句英文可以点一点：单击任意单词（比如 carry 或 further），底部会弹出释义卡。"),
 ]),
 ("导入书籍", [
  ("p", "在书架页点右上角的「＋」，从手机文件里选择要导入的书，支持 EPUB、PDF、TXT 三种格式，可以一次选多本。"),
  ("li", "EPUB：适合小说、杂志等文字书，目录、点词、划线都完整支持。"),
  ("li", "PDF：适合教材、说明书、扫描件，支持目录书签、全文搜索和点词（需 PDF 带文字层）。"),
  ("li", "TXT：纯文本自动分章，适合网文和长篇文章。"),
  ("p", "导入的书保存在本机，不上传任何服务器。书架顶部搜索框可以按书名或作者找书；每本书下方有阅读进度条，点封面继续上次读到的位置。"),
 ]),
 ("点词查词", [
  ("p", "阅读时单击任意英文单词，底部弹出查词卡：音标、中文释义、词频排名，还有发音按钮。内置 ECDICT 离线词典，断网照样查。"),
  ("en", "The gentle breeze moved the leaves, and the water sparkled in the morning light."),
  ("p", "试着点 sparkled 或 breeze。查到的词可以一键「加入生词本」，之后在生词本里翻卡复习。"),
  ("p", "长按选中一段文字，会出现菜单：划线、笔记、复制、翻译、朗读。翻译需要联网，查词不需要。"),
  ("tip", "如果点词没反应，检查阅读设置（Aa）或设置页里的「单击查词」开关是否打开。"),
 ]),
 ("阅读设置：字体、背景、翻页、缩放", [
  ("p", "阅读页点顶部工具栏的「Aa」打开阅读设置，点页面中间可以显示或隐藏工具栏。"),
  ("li", "字号：A− / A＋ 调整，也可以双指捏合缩放——EPUB/TXT 捏合调字号，PDF 捏合调页面大小，松手后记住。"),
  ("li", "行距：− / ＋ 调整行与行之间的距离。"),
  ("li", "字体：衬线、无衬线、圆体、轻细、窄体、等宽六种，点选即时生效。"),
  ("li", "背景：米白、纯白、护眼绿、深灰、纯黑五种，晚上读选深灰或纯黑。"),
  ("li", "翻页模式：分页像纸书一页页翻（点左右或底部上一页/下一页）；滚动像网页连续下滑。"),
  ("p", "底部有进度条，拖动可以快速跳到全书任意位置，旁边显示百分比。所有阅读偏好保存在本机，下次打开自动沿用。"),
 ]),
 ("目录、搜索、书签与笔记", [
  ("p", "阅读页顶部工具栏从左到右：返回书架、目录（☰）、全文搜索（⌕）、书签（⚑）、听书（🎧）、阅读设置（Aa）。"),
  ("li", "目录：点 ☰ 打开抽屉，第一页是本书目录，点章节直接跳转；抽屉里还有笔记、书签、搜索四个页签。"),
  ("li", "全文搜索：点 ⌕ 输入关键词，列出全书所有出现位置，点一条跳过去。"),
  ("li", "书签：读到想标记的位置点 ⚑，之后在目录抽屉的「书签」页签里找回。"),
  ("li", "划线与笔记：长按选中文字，选「划线」或「笔记」；笔记可以写自己的想法，在抽屉「笔记」页签统一查看、删除。"),
 ]),
 ("听书与生词本", [
  ("p", "点顶部 🎧 打开听书：从当前页开始朗读英文，播放/停止、语速 0.8× / 1.0× / 1.2× 可调。查词卡里也有单个单词的发音按钮。"),
  ("en", "Listen to this sentence, then tap any word you do not know."),
  ("p", "底部导航「生词本」收着你收藏的单词：总数、今日待学、已学会一目了然。可以开始背单词翻卡复习（认识 / 不认识），也可以导出文本备份。"),
 ]),
 ("删除书籍与数据", [
  ("p", "删书：在书架上点书封面右上角的「⋯」按钮，选「删除这本书」，确认后删除；也可以长按封面弹出同样的菜单。删除会连同这本书的书签、笔记、划线一起删掉，不可恢复。"),
  ("p", "预置的说明文档删掉后不会再自动出现。设置页「清除全部数据」会删掉所有书籍、生词与设置，操作前请想清楚。"),
  ("tip", "卸载 App 也会清掉本机数据。重要的生词建议先在生词本里导出文本保存。"),
 ]),
 ("版权说明", [
  ("p", COPYRIGHT + "。"),
  ("p", "本说明文档由小茶软件说编写，随小茶阅读 App 内置分发。App 内置词库数据来自开源项目 ECDICT（英汉词典数据库），在此致谢。"),
  ("p", "祝阅读愉快。Read a little, every day."),
 ]),
]

def make_epub(path):
    chapters = []
    for i, (name, blocks) in enumerate(SECTIONS, 1):
        body = [f"<h1>{html.escape(name)}</h1>"]
        for kind, text in blocks:
            t = html.escape(text)
            if kind == "li":
                body.append(f"<p class='li'>• {t}</p>")
            elif kind == "en":
                body.append(f"<p class='en'>{t}</p>")
            elif kind == "tip":
                body.append(f"<p class='tip'>提示：{t}</p>")
            else:
                body.append(f"<p>{t}</p>")
        chapters.append((f"chap{i}.xhtml", name,
            "<?xml version='1.0' encoding='utf-8'?>\n"
            "<html xmlns='http://www.w3.org/1999/xhtml'><head>"
            f"<title>{html.escape(name)}</title><style>"
            "body{font-family:serif;line-height:1.8;margin:5%}"
            "h1{font-size:1.4em}.en{font-style:italic;background:#f3efe4;padding:.6em .8em;border-radius:.4em}"
            ".tip{color:#666;font-size:.92em}.li{margin-left:1em;text-indent:-1em}"
            "</style></head><body>" + "\n".join(body) + "</body></html>"))
    cover = ("<?xml version='1.0' encoding='utf-8'?>\n"
        "<html xmlns='http://www.w3.org/1999/xhtml'><head><title>封面</title><style>"
        "body{font-family:serif;text-align:center;margin-top:25%}"
        "h1{font-size:1.9em}.sub{color:#666}.cr{margin-top:4em;color:#888;font-size:.9em}"
        "</style></head><body>"
        f"<h1>{TITLE}</h1><p class='sub'>EPUB 版 · 内置说明文档</p>"
        f"<p class='cr'>{COPYRIGHT}</p></body></html>")
    manifest = ["<item id='cover' href='cover.xhtml' media-type='application/xhtml+xml'/>",
                "<item id='nav' href='nav.xhtml' media-type='application/xhtml+xml' properties='nav'/>",
                "<item id='ncx' href='toc.ncx' media-type='application/x-dtbncx+xml'/>"]
    spine = ["<itemref idref='cover'/>"]
    for i, (fn, name, _) in enumerate(chapters, 1):
        manifest.append(f"<item id='chap{i}' href='{fn}' media-type='application/xhtml+xml'/>")
        spine.append(f"<itemref idref='chap{i}'/>")
    opf = ("<?xml version='1.0' encoding='utf-8'?>\n"
        "<package xmlns='http://www.idpf.org/2007/opf' unique-identifier='BookID' version='3.0'>"
        "<metadata xmlns:dc='http://purl.org/dc/elements/1.1/'>"
        f"<dc:title>{TITLE}（EPUB版）</dc:title><dc:creator>{AUTHOR}</dc:creator>"
        "<dc:language>zh-CN</dc:language>"
        "<dc:identifier id='BookID'>urn:uuid:xiaocha-reader-manual-epub</dc:identifier>"
        f"<dc:rights>{COPYRIGHT}</dc:rights>"
        "<meta property='dcterms:modified'>2026-12-26T00:00:00Z</meta></metadata>"
        f"<manifest>{''.join(manifest)}</manifest><spine toc='ncx'>{''.join(spine)}</spine></package>")
    nav_items = "".join(f"<li><a href='{fn}'>{html.escape(name)}</a></li>" for fn, name, _ in chapters)
    nav = ("<?xml version='1.0' encoding='utf-8'?>\n"
        "<html xmlns='http://www.w3.org/1999/xhtml' xmlns:epub='http://www.idpf.org/2007/ops'>"
        f"<head><title>目录</title></head><body><nav epub:type='toc'><h1>目录</h1><ol>{nav_items}</ol></nav></body></html>")
    ncx_points = "".join(
        f"<navPoint id='n{i}' playOrder='{i}'><navLabel><text>{html.escape(name)}</text></navLabel>"
        f"<content src='{fn}'/></navPoint>" for i, (fn, name, _) in enumerate(chapters, 1))
    ncx = ("<?xml version='1.0' encoding='utf-8'?>\n"
        "<ncx xmlns='http://www.daisy.org/z3986/2005/ncx/' version='2005-1'>"
        "<head><meta name='dtb:uid' content='urn:uuid:xiaocha-reader-manual-epub'/></head>"
        f"<docTitle><text>{TITLE}</text></docTitle><navMap>{ncx_points}</navMap></ncx>")
    container = ("<?xml version='1.0'?><container version='1.0' "
        "xmlns='urn:oasis:names:tc:opendocument:xmlns:container'><rootfiles>"
        "<rootfile full-path='OEBPS/content.opf' media-type='application/oebps-package+xml'/>"
        "</rootfiles></container>")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/toc.ncx", ncx, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/cover.xhtml", cover, zipfile.ZIP_DEFLATED)
        for fn, _, doc in chapters:
            z.writestr(f"OEBPS/{fn}", doc, zipfile.ZIP_DEFLATED)

def make_pdf(path):
    # HTML -> LibreOffice -> PDF（嵌入中文字体子集，h1 生成书签目录，带文字层）
    import subprocess, tempfile
    parts = ["<html><head><meta charset='utf-8'><style>"
             "@page{size:A5;margin:16mm}"
             "body{font-family:'Noto Sans CJK SC',sans-serif;font-size:11pt;line-height:1.75}"
             "h1{font-size:16pt;page-break-before:always}"
             ".cover{text-align:center;margin-top:55mm}"
             ".cover h1{font-size:26pt;page-break-before:avoid}"
             ".sub{color:#666}.cr{margin-top:35mm;color:#888}"
             ".en{font-style:italic;background:#f3efe4;padding:8px 10px}"
             ".tip{color:#666;font-size:10pt}.li{margin-left:1.2em;text-indent:-1.2em}"
             "</style></head><body>"]
    parts.append(f"<div class='cover'><h1>{TITLE}</h1><p class='sub'>PDF 版 · 内置说明文档</p>"
                 f"<p class='cr'>{COPYRIGHT}</p></div>")
    parts.append("<h1>目录</h1>")
    for i, (name, _) in enumerate(SECTIONS, 1):
        parts.append(f"<p>{i}. {html.escape(name)}</p>")
    for name, blocks in SECTIONS:
        parts.append(f"<h1>{html.escape(name)}</h1>")
        for kind, text in blocks:
            prefix = "• " if kind == "li" else ("提示：" if kind == "tip" else "")
            parts.append(f"<p class='{kind}'>{prefix}{html.escape(text)}</p>")
    parts.append("</body></html>")
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "manual.html")
        open(hp, "w", encoding="utf-8").write("\n".join(parts))
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf",
                        "--outdir", td, hp], check=True, capture_output=True)
        import shutil; shutil.move(os.path.join(td, "manual.pdf"), path)
    # 书签目录 + 元数据（需 pypdf，缺失时跳过，PDF 本身仍可用）
    try:
        from pypdf import PdfReader, PdfWriter
        r = PdfReader(path); pages = {}
        for i, page in enumerate(r.pages):
            t = page.extract_text() or ""
            for name, _ in SECTIONS:
                if i > 1 and name in t and name not in pages:
                    pages[name] = i
        w = PdfWriter()
        for page in r.pages: w.add_page(page)
        w.add_outline_item(title="目录", page_number=1)
        for name, _ in SECTIONS:
            if name in pages:
                w.add_outline_item(title=name, page_number=pages[name])
        w.add_metadata({"/Title": f"{TITLE}（PDF版）", "/Author": AUTHOR,
                        "/Subject": "小茶阅读内置说明文档", "/Keywords": "小茶阅读,使用说明"})
        with open(path, "wb") as f: w.write(f)
    except ImportError:
        pass

if __name__ == "__main__":
    make_epub(os.path.join(ROOT, "manual.epub"))
    make_pdf(os.path.join(ROOT, "manual.pdf"))
    for f in ("manual.epub", "manual.pdf"):
        p = os.path.join(ROOT, f)
        print(f, os.path.getsize(p))
