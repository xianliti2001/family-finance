# family-finance-landing

家财万事通静态宣传站，使用 Vite + Vue 3 + 原生 CSS，不依赖 UI 组件库。

## 开发

```bash
npm install
npm run dev
```

## 构建

```bash
npm run build
```

构建结果输出到 `dist/`，可直接部署到任意静态托管（Nginx、对象存储、GitHub Pages 等根路径站点）。

## 内容维护

- 下载链接、提取码：`src/App.vue` 顶部的 `downloadUrl`、`downloadCode`
- 版本号和文件大小：Hero、下载区文案
- 版本对比：`src/App.vue` 的 `plans`
- 常见问题：`src/App.vue` 的 `faqs`
- 功能截图：替换 `public/images/screenshot-1.png` 至 `screenshot-4.png`，保持文件名不变
- 品牌 Logo：`public/logo.png`

宣传站使用 `./assets`、`./images` 相对资源路径，部署时请将 `dist` 放在站点根目录或子目录。

## GitHub Pages

仓库已包含：

```text
.github/workflows/deploy-pages.yml
```

推送到 `main` 后，GitHub Actions 会自动构建并把 `dist` 部署到 GitHub Pages。

如果使用项目 Pages 地址（`https://<user>.github.io/<repo>/`），当前 Vite
`base: './'` 和页面内相对资源路径已经兼容；如果绑定自定义根域名，也可以直接部署 `dist`。

仓库地址：

```text
https://github.com/xianliti2001/family-finance
```
