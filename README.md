# 小茶阅读 · 英文阅读器

安卓英文阅读器，iBooks 式界面，读英文书点词查义。

## 功能
- EPUB / PDF 导入，书架、目录、阅读进度、书签、笔记、高亮
- 点词查义：内置开源词库 ECDICT（123,635 词），音标、词性、中英文释义
- 词形还原：struggled 自动查到 struggle
- 生词本：阅读中一键收藏，集中复习
- 听书：TTS 朗读
- 阅读设置：字号、行距、背景、翻页方式、深色模式
- 预置一篇原创英文示例短文《A Short Walk》

## 下载
到本仓库 Releases 下载 APK，侧载安装时允许未知来源即可。Android 8.0+。

## 构建
Capacitor 工程。需要 Node.js、JDK 17+、Android SDK。

```bash
npm install
npx cap sync android
cd android && ./gradlew assembleDebug
```

说明：
- `www/index.html` 是应用主体
- `www/dict.json`（约 20MB）未入仓库，由开源词库 ECDICT 生成，构建前自行生成放入 `www/`
- `www/lib/` 下 epub.js / pdf.js / JSZip 为第三方库，未入仓库，按 package.json 依赖取对应版本放入
- 签名 keystore 自行生成，不要提交到仓库

## 词库与许可证
词库数据来源：ECDICT（https://github.com/skywind3000/ECDICT），开源项目，遵循其仓库许可证。
本仓库代码 MIT。示例短文为原创。
