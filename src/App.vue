<script setup>
import { nextTick, ref } from 'vue'

const baseUrl = import.meta.env.BASE_URL
const downloadUrl = 'https://pan.baidu.com/s/1ez2Vi8wvBHUlHsMR2tbAbg?pwd=9999'
const downloadCode = '9999'
const downloadText = `家财万事通 Windows 下载\n链接：${downloadUrl}\n提取码：${downloadCode}`
const copyStatus = ref('')
const fallbackRef = ref(null)
let statusTimer = null

const features = [
  {
    number: '01',
    title: '本地加密存储',
    text: '家庭账本保存在本机，数据库透明加密。无需上传家庭财务数据，也不用记数据库密码。',
    tag: '隐私优先',
  },
  {
    number: '02',
    title: 'AI 拍照记账',
    text: '拍一张票据，自动识别金额、日期和商户。本地 RapidOCR 不限次数，也可选云端识别。',
    tag: '省时',
  },
  {
    number: '03',
    title: '家庭协作与积分',
    text: '成员分角色协作，共享日程、任务、记事和账本；用积分和奖励把家庭事务变成正向循环。',
    tag: '全家一起用',
  },
  {
    number: '04',
    title: '买断无订阅',
    text: '一次购买，长期使用，没有年费、没有强制续费。数据始终掌握在家庭自己手中。',
    tag: '一次买断',
  },
]

const screenshots = [
  {
    src: `${baseUrl}images/screenshot-1.png`,
    alt: '家财万事通首页与本月收支总览',
    label: '首页总览',
    caption: '收入、支出、净资产和家庭动态，一屏看清。',
  },
  {
    src: `${baseUrl}images/screenshot-2.png`,
    alt: '家财万事通 AI 拍照记账识别结果',
    label: 'AI 拍照记账',
    caption: '上传票据，自动生成可核对的流水建议。',
  },
  {
    src: `${baseUrl}images/screenshot-3.png`,
    alt: '家财万事通家庭成员与积分协作页面',
    label: '家庭协作',
    caption: '成员、任务、日程与积分，家庭事务井井有条。',
  },
  {
    src: `${baseUrl}images/screenshot-4.png`,
    alt: '家财万事通新版分类与账本管理页面',
    label: '新版分类',
    caption: '12 个支出一级分类，记账归类更贴近真实生活。',
  },
]

const plans = [
  {
    name: '体验版',
    price: '0 元',
    members: '2 人',
    limits: '每模块最多 10 条',
    ai: '本地 RapidOCR 不限次；云端不可用',
    export: 'CSV',
  },
  {
    name: '标准版',
    price: '99 元',
    members: '8 人',
    limits: '不限',
    ai: '本地不限次；云端 100 次',
    export: 'CSV / Excel',
    featured: true,
  },
  {
    name: '全家版',
    price: '199 元',
    members: '不限',
    limits: '不限',
    ai: '本地不限次；云端 500 次',
    export: 'CSV / Excel / 备份',
  },
]

const faqs = [
  {
    question: '数据存在哪里？',
    answer:
      'Windows 单机版的数据保存在本机，数据库经过加密处理，不会上传到厂商服务器。云版数据存放在对应的家庭服务空间。',
  },
  {
    question: '需要联网吗？',
    answer:
      '日常记账、分类管理和本地 RapidOCR 可以离线使用。软件激活、云版登录、云端 AI 识别和在线服务需要联网。',
  },
  {
    question: '如何激活？',
    answer:
      '单机版在“注册软件”页面复制机器码，联系作者获取对应注册码后激活；云版由平台管理员开通或调整版本。激活后立即生效，无需重装。',
  },
  {
    question: '售后邮箱是多少？',
    answer: '售后与使用咨询请联系 kefu@tili.vip。',
  },
]

async function copyDownloadInfo() {
  if (statusTimer) window.clearTimeout(statusTimer)
  try {
    if (!navigator.clipboard?.writeText) {
      throw new Error('clipboard unavailable')
    }
    await navigator.clipboard.writeText(downloadText)
    copyStatus.value = '已复制链接和提取码'
  } catch {
    await nextTick()
    const field = fallbackRef.value
    if (field) {
      field.focus()
      field.select()
      field.setSelectionRange(0, field.value.length)
      try {
        if (document.execCommand('copy')) {
          copyStatus.value = '已复制链接和提取码'
        } else {
          copyStatus.value = '已选中下载信息，请按 Ctrl+C 复制'
        }
      } catch {
        // 浏览器不允许自动复制时，保留选中状态供手动复制。
        copyStatus.value = '已选中下载信息，请按 Ctrl+C 复制'
      }
    }
  }
  statusTimer = window.setTimeout(() => {
    copyStatus.value = ''
  }, 3200)
}
</script>

<template>
  <div class="landing-shell">
    <header class="site-header">
      <a class="brand" href="#top" aria-label="家财万事通首页">
        <img :src="`${baseUrl}logo.png`" alt="" class="brand-logo" />
        <span class="brand-copy">
          <strong>家财万事通</strong>
          <small>FAMILY FINANCE</small>
        </span>
      </a>

      <nav class="site-nav" aria-label="页面导航">
        <a href="#features">产品卖点</a>
        <a href="#screenshots">界面预览</a>
        <a href="#plans">版本对比</a>
        <a href="#faq">常见问题</a>
      </nav>

      <a class="header-download" href="#download">Windows 下载</a>
    </header>

    <main id="top">
      <section class="hero section">
        <div class="hero-copy">
          <p class="eyebrow">WINDOWS 单机版 · v2.2.0</p>
          <h1>家财万事通</h1>
          <p class="hero-subtitle">
            家庭记账与事务管理，数据存本地，买断无年费
          </p>
          <p class="hero-description">
            把家庭收支、账户资产、日程任务、成员协作和积分成绩放进一个清楚、安静的家庭工作台。
            不订阅，不追踪，数据留在自己手里。
          </p>

          <div class="hero-actions">
            <a class="button button-primary" href="#download">
              <span>Windows 下载</span>
              <span aria-hidden="true">↓</span>
            </a>
            <a class="button button-ghost" href="#features">了解功能</a>
          </div>

          <div class="hero-meta" aria-label="产品信息">
            <span>Windows 10 / 11</span>
            <span class="meta-divider" aria-hidden="true"></span>
            <span>v2.2.0</span>
            <span class="meta-divider" aria-hidden="true"></span>
            <span>安装包约 220MB</span>
          </div>
        </div>

        <div class="hero-visual" aria-label="家庭财务工作台示意">
          <div class="visual-orbit orbit-one" aria-hidden="true"></div>
          <div class="visual-orbit orbit-two" aria-hidden="true"></div>
          <div class="dashboard-card">
            <div class="dashboard-top">
              <div>
                <span class="dashboard-kicker">本月家庭概览</span>
                <strong>刘家的家庭</strong>
              </div>
              <span class="dashboard-dot" aria-hidden="true"></span>
            </div>
            <div class="dashboard-balance">
              <span>家庭净资产</span>
              <strong>¥ 386,420<span>.00</span></strong>
            </div>
            <div class="dashboard-stats">
              <div>
                <span>本月收入</span>
                <strong class="income">+ 18,600</strong>
              </div>
              <div>
                <span>本月支出</span>
                <strong class="expense">- 9,240</strong>
              </div>
            </div>
            <div class="dashboard-chart" aria-hidden="true">
              <span style="height: 46%"></span>
              <span style="height: 66%"></span>
              <span style="height: 52%"></span>
              <span style="height: 82%"></span>
              <span style="height: 68%"></span>
              <span style="height: 92%"></span>
              <span style="height: 76%"></span>
            </div>
            <div class="dashboard-foot">
              <span>本地加密存储</span>
              <span class="secure-mark">已开启</span>
            </div>
          </div>
          <div class="floating-note note-top">
            <span class="note-icon">AI</span>
            <span>票据已识别<span>+ 录入 1 笔</span></span>
          </div>
          <div class="floating-note note-bottom">
            <span class="note-icon note-icon-gold">✓</span>
            <span>本月预算<span>还剩 42%</span></span>
          </div>
        </div>
      </section>

      <section id="features" class="section section-muted">
        <div class="section-heading">
          <p class="eyebrow">WHY FAMILY FINANCE</p>
          <h2>把家庭账本，做成全家都用得上的工具</h2>
          <p>不是只为记账，而是把家庭里的收支、计划和协作放在同一个地方。</p>
        </div>

        <div class="feature-grid">
          <article
            v-for="feature in features"
            :key="feature.title"
            class="feature-card"
          >
            <div class="feature-top">
              <span class="feature-number">{{ feature.number }}</span>
              <span class="feature-tag">{{ feature.tag }}</span>
            </div>
            <h3>{{ feature.title }}</h3>
            <p>{{ feature.text }}</p>
          </article>
        </div>
      </section>

      <section id="screenshots" class="section">
        <div class="section-heading section-heading-row">
          <div>
            <p class="eyebrow">A QUIET WORKSPACE</p>
            <h2>每个家庭成员，都看得懂</h2>
          </div>
          <p class="section-aside">从首页到账本，信息有层次，操作不绕路。</p>
        </div>

        <div class="screenshot-grid">
          <figure
            v-for="(screenshot, index) in screenshots"
            :key="screenshot.src"
            class="screenshot-card"
            :class="{ 'screenshot-card-wide': index === 0 }"
          >
            <div class="screenshot-frame">
              <img :src="screenshot.src" :alt="screenshot.alt" />
            </div>
            <figcaption>
              <span>{{ screenshot.label }}</span>
              <p>{{ screenshot.caption }}</p>
            </figcaption>
          </figure>
        </div>

        <p class="placeholder-note">界面截图占位，实际界面以安装版本为准。</p>
      </section>

      <section id="plans" class="section section-dark">
        <div class="section-heading">
          <p class="eyebrow">SIMPLE PRICING</p>
          <h2>买断使用，不订阅</h2>
          <p>体验版可以先开始；需要更多成员、更多记录和云端识别时，再选择标准版或全家版。</p>
        </div>

        <div class="plans-wrap">
          <table class="plans-table">
            <caption class="sr-only">体验版、标准版和全家版对比</caption>
            <thead>
              <tr>
                <th scope="col">功能</th>
                <th scope="col">
                  体验版
                  <span class="plan-price">0 元</span>
                </th>
                <th scope="col" class="plan-featured">
                  标准版
                  <span class="plan-price">99 元</span>
                </th>
                <th scope="col">
                  全家版
                  <span class="plan-price">199 元</span>
                </th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">成员数</th>
                <td>2 人</td>
                <td class="plan-featured">8 人</td>
                <td>不限</td>
              </tr>
              <tr>
                <th scope="row">模块上限</th>
                <td>每模块 10 条</td>
                <td class="plan-featured">不限</td>
                <td>不限</td>
              </tr>
              <tr>
                <th scope="row">AI 识别</th>
                <td>本地不限次；云端不可用</td>
                <td class="plan-featured">本地不限次；云端 100 次</td>
                <td>本地不限次；云端 500 次</td>
              </tr>
              <tr>
                <th scope="row">导出</th>
                <td>CSV</td>
                <td class="plan-featured">CSV / Excel</td>
                <td>CSV / Excel / 备份</td>
              </tr>
            </tbody>
          </table>
        </div>

        <p class="plans-note">
          一次购买，长期使用；无年费、无强制续费。云端识别次数为一次性发放，不按月重置。
        </p>

        <div class="plans-mobile" aria-label="版本对比卡片">
          <article
            v-for="plan in plans"
            :key="plan.name"
            class="plan-mobile-card"
            :class="{ 'plan-mobile-featured': plan.featured }"
          >
            <div class="plan-mobile-head">
              <div>
                <span>{{ plan.name }}</span>
                <strong>{{ plan.price }}</strong>
              </div>
              <span v-if="plan.featured" class="plan-mobile-badge">推荐</span>
            </div>
            <dl>
              <div><dt>成员数</dt><dd>{{ plan.members }}</dd></div>
              <div><dt>模块上限</dt><dd>{{ plan.limits }}</dd></div>
              <div><dt>AI 识别</dt><dd>{{ plan.ai }}</dd></div>
              <div><dt>导出</dt><dd>{{ plan.export }}</dd></div>
            </dl>
          </article>
        </div>
      </section>

      <section id="download" class="section download-section">
        <div class="download-copy">
          <p class="eyebrow">DOWNLOAD FOR WINDOWS</p>
          <h2>把家庭账本，带回自己的电脑</h2>
          <p>
            Windows 10 / 11 · v2.2.0 · 安装包约 220MB。下载后运行安装包，按向导完成安装即可。
          </p>

          <div class="download-actions">
            <a
              class="button button-primary button-large"
              :href="downloadUrl"
              target="_blank"
              rel="noopener noreferrer"
            >
              打开百度网盘下载
            </a>
            <button class="button button-outline button-large" type="button" @click="copyDownloadInfo">
              复制下载信息
            </button>
          </div>
          <p class="copy-status" role="status" aria-live="polite">{{ copyStatus }}</p>
          <p class="download-hint">保存到本地后安装。首次启动会初始化本地加密数据库。</p>
        </div>

        <aside class="download-card" aria-label="下载信息">
          <div class="download-card-top">
            <span>百度网盘</span>
            <span class="download-version">v2.2.0</span>
          </div>
          <div class="download-row">
            <span>下载链接</span>
            <a :href="downloadUrl" target="_blank" rel="noopener noreferrer">{{ downloadUrl }}</a>
          </div>
          <div class="download-row">
            <span>提取码</span>
            <strong class="download-code">{{ downloadCode }}</strong>
          </div>
          <textarea
            ref="fallbackRef"
            class="copy-fallback"
            readonly
            :value="downloadText"
            aria-label="下载信息文本，可手动复制"
          ></textarea>
          <div class="download-card-foot">
            <span>Windows 单机版</span>
            <span>约 220MB</span>
          </div>
        </aside>
      </section>

      <section id="faq" class="section section-muted">
        <div class="section-heading">
          <p class="eyebrow">QUESTIONS & ANSWERS</p>
          <h2>常见问题</h2>
          <p>开始之前，先把最常被问到的事情说清楚。</p>
        </div>

        <div class="faq-list">
          <details v-for="item in faqs" :key="item.question" class="faq-item">
            <summary>
              <span>{{ item.question }}</span>
              <span class="faq-plus" aria-hidden="true">+</span>
            </summary>
            <p>
              {{ item.answer }}
              <template v-if="item.question === '售后邮箱是多少？'">
                <a href="mailto:kefu@tili.vip">kefu@tili.vip</a>
              </template>
            </p>
          </details>
        </div>
      </section>
    </main>

    <footer class="site-footer">
      <div class="footer-brand">
        <img :src="`${baseUrl}logo.png`" alt="" class="footer-logo" />
        <div>
          <strong>家财万事通</strong>
          <p>家庭记账与事务管理，数据存本地，买断无年费。</p>
        </div>
      </div>
      <div class="footer-meta">
        <a href="mailto:kefu@tili.vip">kefu@tili.vip</a>
        <span>© 2026 家财万事通 · 保留所有权利</span>
      </div>
    </footer>
  </div>
</template>
