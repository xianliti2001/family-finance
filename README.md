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

宣传站使用站点根路径资源 `/assets`、`/images`，对应自定义域名
`https://tili.vip/`。如部署到其他路径，请同步修改 Vite `base` 和页面资源地址。

## GitHub Pages

仓库已包含：

```text
.github/workflows/deploy-pages.yml
```

推送到 `main` 后，GitHub Actions 会自动构建并把 `dist` 部署到 GitHub Pages。

## 独立域名

GitHub Pages 自定义域名为：

```text
tili.vip
```

`public/CNAME` 已包含该域名，构建后会复制到 `dist/CNAME`。GitHub Pages 的
`build_type` 已设置为 `workflow`，由本仓库 Actions 部署。

DNS 需要将 `tili.vip` 的 A 记录指向 GitHub Pages：

```text
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

如果使用 `www.tili.vip`，将其 CNAME 指向：

```text
xianliti2001.github.io
```

线上地址：

```text
https://tili.vip/
```

仓库地址：

```text
https://github.com/xianliti2001/family-finance
```
