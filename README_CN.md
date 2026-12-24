# Ning Song Research Group 网站第二版（Publications 扩充至 2021 年起）

这是一个完整、可直接打开、可免费部署到 GitHub Pages 的英文科研课题组网站。采用纯 HTML + CSS + JavaScript，无须购买服务器，也不需要安装前端框架。

## 第二版更新内容

- Publications 页面现收录 28 项经过核对的研究成果，时间范围为 2021-2027 年卷期（其中 2027 年卷期的 Ag-Ni 金属化论文已于 2026 年 10 月在线发表）。
- 2022 年公开记录包含一篇光伏薄膜沉积书籍章节及一项会议报告，已与期刊论文明确区分。
- 新增 2023、2024、2025、2026 年相关期刊文章，保留 DOI 链接和年份搜索。
- 官网列表为经过筛选的研究成果，并非宋宁老师完整的全部发表记录，完整记录请参见 UNSW 官方页面。

## 1. 如何查看网站

将 ZIP 文件解压到一个文件夹，双击其中的 `index.html`，即可在浏览器查看首页。顶部菜单对应六个完整页面：

- Home (`index.html`)
- Research (`research.html`)
- People (`people.html`)
- Publications (`publications.html`)
- News (`news.html`)
- Contact (`contact.html`)

首次打开时如未联网，Google Fonts 会自动回退到系统字体；宋宁老师的官方头像使用 UNSW 线上链接，因此需要联网才能显示。其他网站插图均是本项目生成的原创 SVG 文件，无网络依赖。

## 2. 如何修改网站内容

所有人员、研究方向、论文、新闻、联系方式集中在 `content.json` 中：

- `members`：修改姓名、身份、毕业／在读分类
- `research`：修改四个研究方向
- `publications`：添加文章、DOI、年份、期刊
- `news`：添加新闻及原文链接
- `site`：修改课题组名称和联系方式

编辑 JSON 后，在本文件夹运行：

```bash
python3 build.py
```

六个 HTML 页面即自动更新（不需第三方 Python 依赖）。如果不想使用 Python，也可以直接编辑 HTML 文件，但建议统一修改 JSON 以避免多处内容不一致。`make_art.py` 用于重新生成矢量科研插图，日常维护不需要运行。

## 3. 如何把网站发给别人？

**仅发送 ZIP**：你可以直接把本压缩包发给导师或课题组成员；对方解压后双击 `index.html` 查看。但这种方式不是线上网站，对方需要下载文件。

**希望别人点链接就看到网站（推荐）**：用 GitHub Pages 免费托管，完成后把公开网址发出去。具体步骤如下。

## 4. 如何发布到 GitHub Pages

1. 登录 GitHub，创建一个 Public repository，例如 `ning-song-group`。
2. 把本文件夹内的 `index.html`、五个其他 HTML、`assets/` 目录以及可选的 `content.json`、`build.py` 上传到仓库根目录。
3. 打开仓库的 **Settings → Pages**。
4. 在 **Build and deployment** 中选择 `Deploy from a branch`，Branch 设为 `main`，Folder 设为 `/ (root)`，保存。
5. 网站将使用类似 `https://<GitHub用户名>.github.io/ning-song-group/` 的网址；具体链接以 GitHub Pages 设置页显示为准。

网站所有内部链接均为相对路径，可部署到 GitHub Pages 项目仓库，不需要修改路径。

完成后可直接把 `https://<GitHub用户名>.github.io/ning-song-group/` 发给别人；该链接仅为格式示例，GitHub Pages 可能需要几分钟生成实际网址，具体以 Settings → Pages 显示的链接为准。仓库必须公开（除非账户/组织支持更高级的私人发布配置）；公开仓库中的代码和 content.json 都可以被其他人看到，因此不要放内部未公开资料。

如需使用学校 `unsw.edu.au` 子域名，需要先向 UNSW 对应 IT／品牌管理部门确认政策与申请流程。

## 5. 上线前建议确认

- **成员名单**：人员及就读状态按你提供的名单录入，共负责人 1 人、现任人员及学生 6 人、校友 4 人。没有擅自添加个人邮箱、研究方向或未经确认的个人主页。
- **成员照片**：暂时用姓名首字母设计头像，避免将同名人士的照片误用。后续可替换为课题组成员授权照片。
- **PI 照片**：当前仅通过官方 UNSW 图片 URL 远程显示，并未把该照片复制打包。公开上线前建议获得相应使用许可，或换成课题组自主提供的照片。如果想完全移除该图片，可修改 `content.json` 的 `portrait_url`，并替换网页中相应标签样式。
- **UNSW 视觉规范**：本站使用文本标明 UNSW 隶属关系，没有复制 UNSW 官方 Logo；申请 `unsw.edu.au` 域名或代表学校正式发布时，按学校规范审批。
- **论文列表**：已扩充至 2021 年起的 28 项公开成果。2027 年卷期的论文在 2026 年 10 月已在线发表；2022 年条目不是期刊论文。当前为经过核对的精选论文／其他科研产出，非完整论文数据库。完整公开记录链接到 UNSW Research。
- **联系方式**：使用 UNSW 公开职工邮箱 n.song@unsw.edu.au。

## 6. 信息来源（2026 年 11 月 11 日核对）

- [Ning Song — UNSW 官方主页](https://www.unsw.edu.au/staff/ning-song)
- [Ning Song — UNSW Research](https://research.unsw.edu.au/people/dr-ning-song)
- [Ning Song — UNSW Research 发表记录](https://research.unsw.edu.au/people/dr-ning-song/publications)
- [Ning Song — UNSW Research 会议成果](https://research.unsw.edu.au/people/dr-ning-song/publications?page=1)
- [IntechOpen: Thin Film Deposition Technologies and Application in Photovoltaics (2022)](https://doi.org/10.5772/intechopen.108026)
- [Elsevier: Ag-Ni metal pastes article (2027 volume; online 2026)](https://doi.org/10.1016/j.solmat.2026.114809)
- [UNSW Research — Publications](https://research.unsw.edu.au/people/dr-ning-song/publications?type=journalarticles)
- [ARENA: AI-accelerated PV material discovery](https://arena.gov.au/projects/ai-accelerated-pv-material-discovery/)
- [pv magazine: Silver-free Al contacts (2026)](https://www.pv-magazine.com/2026/06/10/unsw-trina-solar-design-silver-free-back-contact-pv-cell-with-screen-printed-aluminum-contacts/)
- [pv magazine: Localised poly-Si thinning (2026)](https://www.pv-magazine.com/2026/01/08/localized-polysilicon-thinning-improves-topcon-solar-cell-performance/)

所有科研 SVG 插图属于本次网站创作素材。网站现为可编辑的初版概念，正式发布前仍应由课题组确认文案与成员资料。
