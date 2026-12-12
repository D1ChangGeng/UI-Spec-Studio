# 现代软件的界面细节

[十八条宪法](README.md) · [跨产品分析](SOFTWARE.md) · [实验反例](COUNTEREXAMPLES.md) · [来源与指纹](../evidence/v1.24.0/workspaces/sources.json)

这次重点看已经开始工作的界面。读者可以先看同一问题的两种解法。看完 [Linear](#p01) 再看 [Notion](#p02)，想想为什么一个可以拿掉横线，另一个需要细密的网格。看完 [Claude Code](#p03) 再看 [ChatGPT](#p04)，判断什么时候应该像终端，什么时候需要像一页排过版的文章。最后把 [TradingView](#p07) 和 [Focus Friend](#p17) 放在一起，看表达性应该出现在哪里。

**看图的边界。** 主样本为 2024 至 2026 年发布或更新的界面，也包括截至 2026 年 12 月 12 日仍能查到的官方产品页和帮助图。未标日期的图片只代表所取样张。选择依据是可辨识的产品惯例、实际工作对象和任务差异。这里没有做市场份额或连续活跃度排名，也没有要求软件必须在这三年内首发。

下面的图名可以打开原图。产品名下的来源说明负责还原上下文。说明箭头、红框、聚光、局部放大、宣传图的渐隐与设备边框都要先剔除。对照图用于判断可见关系，关键图另作放大或分时查看。下文的感受属于设计评审。动图只按实际取样解读，静图无法证实点击结果、延迟、焦点或辅助技术体验。

<a id="p01"></a>

## P01 Linear · 能顺着一列往下看，也能顺着一行读完

[2024 年结构改版][s-lin] · [2026 年 3 月改版][s-li] · [2026 年 8 月和 12 月更新][s-l5]

先看[导航分区][i-lin-5]与[侧栏对齐线][i-lin-17]。最上方的应用动作与左侧目录确定了工作区位置。收藏项和团队的图标落在稳定的窄列里，子项的退进表示隶属关系。眼睛可以跳过图标，直接寻找名称。到了[新版侧栏][i-li-3]，非当前项变轻，图标缩小，行间却更松。**局部变松能让整体看起来更紧凑**，因为一团密集亮点不再把注意力拉回边缘。

[标签行][i-li-5]把可识别的固定项收成图标，把宽度让给需要读出名称的活动项。[边界处理][i-li-7]里部分可见分隔减弱，选中项仍被识别为一个整体。再看[团队计划][i-l5-13]。文字描述从标题下方起笔，绕开左侧图标。远端的优先级、负责人、团队和进度各守一列。蓝色虚线是讲解标记。[文档首页][i-l5-1]却让封面式预览回到画面中央，预览的轮廓帮助识别不同文档。

**裁决 C05、C14、C15。** 先修缩进、字形重心和状态列，再判断边框是否多余。把三条记录改成无图标、两行标题和三位数计数。选中其中一条再移过相邻行。如果文字换了起点，或每次都得重新寻找负责人，继续修。不要从宣传图边缘取样决定文字对比度。

<a id="p02"></a>

## P02 Notion · 让文档和数据库用两种节奏

[数据库视图][s-no2] · [侧栏][s-no3] · [2025 年 9 月][s-n4] · [2026 年 10 月][s-n7]

看[Projects 表格][i-no2-5]。标题前有一个偏重的文件夹图形。下一行左侧是视图，右侧摆过滤、排序、搜索与蓝色 New。进入内容层，强色面积骤减，日期压在固定列，浅色标签只包住表示工作量的词。浅细网格有实际工作，一旦去掉时间列之间的边界，邻近日期的归属就更难扫。红色讲解框不属于表格。[布局选择][i-no2-2]只浮起一块小面板，当前记录仍然提供背景。

再看[待办文档][i-no3-4]。大图标、标题、可直接读写的行留出了另一种呼吸。[版本回顾][i-n7-5]把时间和作者放到左边，主要面积给文档，差异落在改变的字词上。[公式编辑][i-n4-8]把修改、公式和预览放在同一局部。[行级权限][i-n4-4]则需要把“谁对哪些记录能做什么”写清楚，不能追求无字图标。

**裁决 C06、C07、C15。** 页面外层可以宽松，真正要比较的区域要缩短相邻值之间的视觉距离。让一列为空，再打开属性菜单，检查仍能指出列、受影响的记录和返回位置。文档的留白不应平均发给每个单元格。

<a id="p03"></a>

## P03 Claude Code · 一行的语法可以代替一整张卡片

[2025 年 9 月固定版本演示][s-ch] · [三种工作环境][s-c12] · [VS Code 扩展][s-cc3] · [2026 年 4 月桌面版设计说明][s-c11]

把[终端演示][i-ch-1]停在不同时间。同一文件只算一个来源，以下为约数。

| 秒 | 能看见的变化 | 保留的关系 |
|---|---|---|
| 2、9 | 版本、目录和输入起初在一起，提交后出现回答与正在工作的短行 | 输入区仍有自己的起止边界。欢迎图形随内容向上离开。 |
| 15、22 | Read 和 Search 形成一列。完成结果用缩进和折线字符接在所属动作下 | 横向留给文件名和结果，颜色只点亮少量状态。 |
| 27、31 | 日志增长，橙色活动行从识别测试配置变成执行测试，下一步另起轻量一行 | 历史、正在发生和即将发生可以分开读。 |
| 36、41 | 某条命令的红色错误仍然可见，后面还有别的读取记录 | 单步错误和任务总状态可以同时存在。不能凭这两帧宣布整个任务成功或失败。 |

对照[终端产品图][i-c12-27]、[编辑器产品图][i-c12-28]、[网页分支选择][i-c12-29]与[完整扩展画面][i-cc3-2]。在编辑器里，文件树、代码和对话各有阅读起点。变更片段缩进到文件操作之下，输入区边缘的暖色与活动标记呼应。桌面版说明还明确提供不同日志详略级别。这个行为来自文字资料，不能从终端演示推出来。

**裁决 C03、C14、C17。** 看一项结果是否能沿着缩进找回文件和动作。收起常规输出后，仍须找得到失败、待确认范围、受影响对象与停止入口。任何只有颜色能分辨的状态都要补足其他线索。不要复制示例终端的低亮度。

<a id="p04"></a>

## P04 ChatGPT · 问题、回答和下一次输入有三种重量

[2024 年 10 月 Canvas][s-g5] · [发布记录][s-g8] · [项目帮助图][s-gp3]

[2025 年 3 月手机对话][i-g8-21]让简短问题靠右收在一小片浅底里，较长的回答从稳定的左边起笔。[嵌套引用][i-g8-20]靠细竖线和递进的文字起点继续排版，列表仍能沿着同一条阅读路径走。[局部失败][i-g8-13]有边界和 Retry，操作关系比一句悬在页面底部的报错清楚。它没有说明所有失败原因都能靠通用一句话交代。

[桌面草稿][i-g8-14]把上一条回复的动作和下一条输入分开。[2025 年 5 月手机输入][i-g8-12]把添加与工具收在左侧，把语音相关操作放在右端。[录音界面][i-g8-24]用波形、时长和取消动作占用当前需要的空间。[项目中的会话][i-gp3-4]又把日期放到行尾，头像和标题维持稳定的阅读次序。[Canvas 首发图][i-g5-1]里编辑对象拥有大区块和自己的标题，对话负责辅助。

**裁决 C10、C13、C16。** 单人对话可借助位置区分角色，长回复优先让正文连贯。换成群聊要恢复发送者和时间。用多行草稿、长引用、一次旧消息失败和键盘一起检验。草稿必须保留，但要能看出正在编辑的是哪条消息。

<a id="p05"></a>

## P05 Google Antigravity · 同样是左右两栏，关系可以完全不同

[2025 年 11 月发布介绍][s-ag2] · [2026 年 12 月 11 日更新的官方教程][s-ag3]

[早期编辑器][i-ag2-2]里中央保留文件区，右侧是辅助对话。新版教程的[新会话][i-ag3-3]用窄侧栏标识工作区，输入附近保留机器与项目上下文。[两段并行会话][i-ag3-10]各自有项目、名称和局部动作。两侧的标题条在同一高度，正文长度各自生长，短的一边没有硬塞卡片填平。

[计划审阅][i-ag3-22]与[结果回顾][i-ag3-26]把右边交给可以被阅读和批注的对象。此时右栏需要自己的排版和操作，左栏留下触发这份材料的上下文。[权限选择][i-ag3-12]在输入处展开，每个选项附一句后果说明。图中选中项仅是教程状态。

**裁决 C02、C15、C17。** 分栏前先判断两个区块是平级任务、工具与作品，还是原件与解释。分别关闭右栏、切到另一个同名项目、再返回，核对操作归属。不能因为两栏等宽就判失衡，也不能让一个没有对象名称的全局按钮控制两个任务。

<a id="p06"></a>

## P06 T3 Code · 用很小的差别区分许多同时发生的事

[官方产品图][s-t3] · [线程工作区说明][s-ta] · [2026 年 12 月仓库样张][s-th]

[四个并行任务][i-t3-7]中，左侧列表挤得较紧，项目小标记、名称、相对时间和状态有规律地重复。中段只说派出了几项工作、在等谁、如何停止。右上角 Lineage 列出具体任务和耗时。右侧有边界，中央仍留出一整片连续空间，输入和正文共用起点。深色没有消除层级，组成层级的是位置、局部明度、缩进和信息详略。

[线程侧栏][i-ta-1]和[右侧工作面][i-ta-2]分别突出批量管理和打开工具的区域。高亮属于说明素材。[桌面与手机并列图][i-th-1]里，桌面有结果表和变更摘要，手机显示另一条任务的批准请求。它们不是同一会话的前后帧。应学习的是把决定所需的对象与动作留在小屏内，跨端同步要实测。

**裁决 C02、C14、C17。** 同一状态出现两次时，第二处应增加定位、决策或诊断能力。恢复同名线程、一个长文件名和一次待批准动作，检查是否能看出正在影响哪个项目。生产版还要单查弱文字和小图标的可辨性。

<a id="p07"></a>

## P07 TradingView · 图层多，坐标仍然连续

[Supercharts 说明][s-tv] · [2025 年 5 月排序][s-tv5] · [2026 年 10 月对象树][s-tv4]

[主图与指标][i-tv-8]中，绘图工具贴左边，价格与指标各有数轴，日期留在最下面。竖向定位线能在相同时间穿过上下两块数据。淡网格给方向，细小的价格标签把数值接到轴上。若把两个图分别包进带大内边距的卡片，时间位置容易因标签宽度不同而错开。教程中的红框与箭头仅用于讲解。

[分组绘图][i-tv4-1]把选中的几段线、端点和右侧对象树中的选区对应起来。[图层排序][i-tv5-2]则把选项留在待排序对象附近。用一条线同时检查图、时间、单位和树中的位置，比要求首页少放几个工具更有用。

**裁决 C07、C11、C15。** 同一时刻要能跨图找回。把纵轴值变长，收起又展开对象栏，再检查对齐。涨跌颜色须遵守目标市场习惯并有非颜色线索，不能把某张图的颜色升格为行业统一规范。

## 另外十一款产品如何检验这些判断

以下界面用来挑战从桌面工作软件归纳出的直觉。手表上一个有分量的数字、儿童式插画或者两枚并重的按钮，都可以比“细字、低饱和、少装饰”更合适。P12 至 P18 使用同一份[Apple 2025 年获奖产品展示][s-a1]，只据单帧分析其公开展示的局部品质。

<a id="p08"></a>

### P08 DaVinci Resolve · 当工具真的很多

[DaVinci Resolve 21][s-rv] 的[剪辑页][i-rv-15]把素材、双监看窗、检查器和时间线接在一起。镜头内容保留自己的色彩，工具外壳退成暗灰，红色播放头以一根细线穿过多条轨道。改到[调色页][i-rv-16]，节点、调色轮与示波器成为工作对象。[音频页][i-rv-18]需要密集的电平表。[照片页][i-rv-13]则把面积还给单张影像。

**C05、C15。** 让同一产品的不同模式改变面积分配。保留共同的模式定位和可识别的当前素材。高亮轨道、警示和作品本身应当可以分别读出。暗底并不自动让画面显得专业。

<a id="p09"></a>

### P09 Slack · 把人和消息找回来

[官方上手示意][s-sl]中的[全局入口][i-sl-1]和[频道内部][i-sl-2]让侧边紫色与白色阅读区承担不同职责。头像帮助定位人物，表情反应贴着消息往下排。[撰写区域][i-sl-3]把消息操作和编辑操作放在不同边缘。编号与指示线是教程标记，图中灰条不是生产版文字。

**C11、C16。** 把双人助手对话改成四人协作后，保住发件人、被回复对象和上下文。品牌色可以占据一整条侧边，前提是未读、选择、提及和键盘焦点仍能分开读。

<a id="p10"></a>

### P10 Raycast · 缩短离开输入位置的距离

[2026 年 9 月的行内表情选择][s-r7]把检索插进当前输入。[演示封面][i-r7-1]把一小段候选项提亮。[笔记图像功能][s-r6]的[宣传图][i-r6-1]则给内容预览更多空间。斜放、渐隐和大标题都属于宣传表现。它们没有证明窗口实际倾斜、覆盖范围恰当或焦点恢复成功。

**C10、C15。** 有价值的是让人选完继续输入。用长候选词、输入法组合和 Esc 检验文字是否保住。若插入前需要对比多项细节，允许打开更大的选择面。

<a id="p11"></a>

### P11 Flighty · 实用和纪念可以拥有不同的情绪

[官方产品页][s-fl]中的[行程][i-fl-14]把地图让给空间关系，亮色底页交给航班列表。左边的大数字帮助读出时间差，路线、机场和状态留在同一行组。[飞行回顾][i-fl-15]把同样的路线换成紫色世界地图，距离和次数像个人纪录。[2026 Passport][s-fl2] 的[封面][i-fl2-6]进一步把它处理成纪念册。

**C04、C18。** 保留路线作为同一个人的旅行线索。转机时先能读到延误与机场，回顾时允许停下来欣赏地图。大色块与装饰是否成立，取决于眼前是赶路还是回忆。

<a id="p12"></a>

### P12 Detail · 触控剪辑的密度

[iPad 剪辑画面][i-a1-2]上方是人物与字幕，下方只给当前几条彩色轨道和一排工具。预览是最亮的东西。与 P08 的多窗剪辑相比，它把注意力集中在一处画面和一处剪辑位置。**C05、C15** 要求在分屏与触控时还能同时读出这两个位置。图中黑边不能拿来推断可点击范围。

<a id="p13"></a>

### P13 Essayist · 页边空白有具体用途

[论文编辑器][i-a1-3]让白纸本身承载行长和页边界。浮出的辅助菜单贴近正文，选段与页码关系仍在。**C06、C15** 允许大块空白保留纸张感。把菜单移到页末、换成长引文，若挡住要核对的文字，就要改变落点。

<a id="p14"></a>

### P14 Tiimo · 一次对话可以变成可扫读的计划

[日程调整][i-a1-1]上半段保留问答，下半段变成有时间和活动图标的短行。重复的是每天要识别的活动，行首图标有助于分段。**C14、C16** 要求查看同日多个近似任务能否分清。仅凭排出的日程不能声称已经同步到日历。

<a id="p15"></a>

### P15 Strava · 庆祝不能吞掉成绩

[手表完赛][i-a1-5]里彩屑环绕头像，底下的 7:28 和 7:25 并排，可直接比较。原纪录与新纪录都有文字标签。**C07、C18** 保留这一次庆祝。把头像替换为长名字，或减少动态效果，仍应先读得出两个数字与它们的意义。

<a id="p16"></a>

### P16 Be My Eyes · 两个强动作可以同时成立

[身份选择][i-a1-15]里，请求视觉协助和成为志愿者都是饱满的蓝色按钮，各自带一行解释。这里的并重体现两类不同来访者。**C02、C05** 要求两条路都好找。若进入具体任务后再询问不可逆操作，则要重新确定风险和视觉权重。获奖样张不能代替读屏和大字测试。

<a id="p17"></a>

### P17 Focus Friend · 情绪本身可以是工作的一部分

[专注页面][i-a1-16]用带透视的房间和角色占据中心，暖色标题和粗轮廓像一本小绘本。倒计时单独读在下方，画面没有在角色旁堆出一圈成就统计。**C09、C18** 允许角色保留主位。要核验它与专注过程的实际联系，还需查看开始、暂停和结束，单帧不能证明陪伴有效。

<a id="p18"></a>

### P18 StoryGraph · 阅读对象先于推荐算法

[书目详情][i-a1-17]把封面、书名、作者和阅读状态靠在一起，再往下才是标签、阅读匹配与说明。小封面在这里提供版本识别。**C08、C09、C14** 要求替换成长书名、另一版封面和缺图记录后，身份信息仍连得起来。保留书的辨识度，同时检查密集文字能否放大。

## 三个可直接带回评审的问题

1. **目光刚刚停在哪里。** 从上一条记录移到下一条，名字、当前值和末端动作是否还在预期位置。图标和中文在同样大的框里，不保证看起来一样重。
2. **这个状态比上一刻多告诉了我什么。** 如果常驻说明、浮层与侧栏都在重复同一句话，应把位置留给用户要判断的差异。若不同位置分别服务定位、行动与核对，就让它们承担不同详略。
3. **拿掉某个细节，究竟损失了什么。** 可能是任务线索，也可能是一本书、一次旅程或一种仪式才有的情绪。能观察到这些损失，才知道哪里值得多花力气。

回到[实验反例与复测](COUNTEREXAMPLES.md)，看相同判断怎样淘汰一个“功能通过”的做法，以及什么时候需要撤销删减。

[s-lin]: <https://linear.app/now/how-we-redesigned-the-linear-ui>
[s-li]: <https://linear.app/now/behind-the-latest-design-refresh>
[s-l5]: <https://linear.app/changelog>
[s-no2]: <https://www.notion.com/help/views-filters-and-sorts>
[s-no3]: <https://www.notion.com/help/navigate-with-the-sidebar>
[s-n4]: <https://www.notion.com/releases/2025-09-18>
[s-n7]: <https://www.notion.com/releases/2026-10-13>
[s-ch]: <https://github.com/anthropics/claude-code/tree/33f1bfe5d85c3625915a2afb39f309383a583db4>
[s-c12]: <https://claude.com/product/claude-code>
[s-cc3]: <https://code.claude.com/docs/en/vs-code>
[s-c11]: <https://claude.com/resources/articles/claude-code-desktop-redesign>
[s-g5]: <https://openai.com/index/introducing-canvas/>
[s-g8]: <https://help.openai.com/en/articles/6825453-chatgpt-release-notes>
[s-gp3]: <https://help.openai.com/en/articles/10169521-projects-in-chatgpt>
[s-ag2]: <https://developers.googleblog.com/en/build-with-google-antigravity-our-new-agentic-development-platform/>
[s-ag3]: <https://codelabs.developers.google.com/getting-started-google-antigravity>
[s-t3]: <https://t3.codes/>
[s-ta]: <https://t3.codes/docs/thread-sidebar>
[s-th]: <https://github.com/pingdotgg/t3code/tree/9f6a9303565e34d63d7ec6a89b82f9ddf8db4f3e>
[s-tv]: <https://www.tradingview.com/support/solutions/43000748166-how-to-get-started-with-supercharts/>
[s-tv5]: <https://www.tradingview.com/blog/en/sort-your-drawings-with-ease-52037/>
[s-tv4]: <https://www.tradingview.com/blog/en/nested-drawings-groups-61714/>
[s-a1]: <https://www.apple.com/newsroom/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/>
[s-rv]: <https://www.blackmagicdesign.com/products/davinciresolve/>
[s-sl]: <https://slack.com/help/articles/360059928654-How-to-use-Slack--your-quick-start-guide>
[s-r7]: <https://www.raycast.com/changelog/macos/2-1>
[s-r6]: <https://www.raycast.com/changelog/macos/2-10>
[s-fl]: <https://flighty.com/>
[s-fl2]: <https://flighty.com/passport>
[i-lin-5]: <https://webassets.linear.app/images/ornj730p/production/73b5bcd3d1d73d0b15322d5cbb57c0aae7ff7b5f-2352x1380.png?q=95&auto=format&dpr=2>
[i-lin-17]: <https://webassets.linear.app/images/ornj730p/production/88c9e424655d613e5ccd5e260b7cc1a692d3c068-2352x2808.png?q=95&auto=format&dpr=2>
[i-li-3]: <https://webassets.linear.app/images/ornj730p/production/b6d6be14c96978b10553cfb9205be1065087e793-3904x2720.png?q=95&auto=format&dpr=2>
[i-li-5]: <https://webassets.linear.app/images/ornj730p/production/51c8d03e31853bae9491d8ac5f05bdf1d7921236-3904x2160.png?q=95&auto=format&dpr=2>
[i-li-7]: <https://webassets.linear.app/images/ornj730p/production/67561baa677fbc429d94edd080e95aecabb6bae2-3904x2720.png?q=95&auto=format&dpr=2>
[i-l5-13]: <https://webassets.linear.app/images/ornj730p/production/4a9c8a92201a695eeaa5f3a6fccb507adac9c661-3600x2080.png?q=95&auto=format&dpr=2>
[i-l5-1]: <https://webassets.linear.app/images/ornj730p/production/0d7012e54fb03bc0e4923c3228103758fdc3776d-3840x2160.png?q=95&auto=format&dpr=2>
[i-no2-5]: <https://images.ctfassets.net/spoqsaf9291f/2KRCKUbMb1AYfqJUWafwSr/03dfbdd1149dfbc3525543d373925722/Group_158.png?w=3840&q=55&fm=webp>
[i-no2-2]: <https://images.ctfassets.net/spoqsaf9291f/nfJxbTGWexijW7BSAEPZL/a39afeb87300553e7fb97fc7006d320d/layouts.png?w=3840&q=55&fm=webp>
[i-no3-4]: <https://images.ctfassets.net/spoqsaf9291f/2tpJheiXLOwBH9ZdZGnQt3/514bd06e33972f166580fa5c50bcdbdf/Group_61.png?w=3840&q=55&fm=webp>
[i-n7-5]: <https://images.ctfassets.net/spoqsaf9291f/4lW0F73dakLJxcm81shPmE/73d5e4877272e07cd4a3ac863706f074/See_the_context_behind_every_change.jpg?w=3840&q=55&fm=webp>
[i-n4-8]: <https://images.ctfassets.net/spoqsaf9291f/3MvbIwYDEwkRXMKLLA9fU9/3dddabe5c3c0f8f4633ff36dd1549ecb/September2025_WhatsNew_AI-Formulas.jpg?w=3840&q=55&fm=webp>
[i-n4-4]: <https://images.ctfassets.net/spoqsaf9291f/Ghiaf2cfDzdcG0lAVOHOI/20632c1734ed58ac41f63a06086b6791/image__1___3_.png?w=3840&q=55&fm=webp>
[i-ch-1]: <https://raw.githubusercontent.com/anthropics/claude-code/33f1bfe5d85c3625915a2afb39f309383a583db4/demo.gif>
[i-c12-27]: <https://assets.claude.com/d4645137a0c197beee5313fedbf9417d035452fc.webp>
[i-c12-28]: <https://assets.claude.com/454390de9d9ccefb6082b7c2440c7547c1ec3964.webp>
[i-c12-29]: <https://assets.claude.com/60bc422c7916679b221ea6d55ba27adc584ac66e.webp>
[i-cc3-2]: <https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-extension-interface.jpg?fit=max&auto=format&n=ixJJjRL6jU0loJl0&q=85&s=2177da3ae90f8b9c30b54771df93968f>
[i-g8-21]: <https://images.ctfassets.net/j22is2dtoxu1/intercom-img-bc7baab448365e64b05009d1/59d1f12eafd281e19abc1cf5fe30d8bd/AD_4nXd0p_mRlTA_FnrPiIV0jH_tzHwCId0GfaySOwJW1KcIPxdMybi8lQNl-QvFbfJE2zn0_tzugcvyqArLXeeuxgz05Yrid11hkGVzsRJF-aD4UQkfjjqriR_jgSMh?q=80&fm=webp&w=420>
[i-g8-20]: <https://images.ctfassets.net/j22is2dtoxu1/intercom-img-9d8031745ca40a3c54808a14/e9e6a4f3272e94868ca6f4cbe66c97ea/AD_4nXdx0xvUMu7k2329Y9KWsEzX-7r6dYFy7XuZFHETFnGWCLWWhPdFrDFzuALMTQwLjAmxpJuFUmSRYkTuG01qn-iJcV5MggMPqwuZs647yXrq4ey6t3xtxf8Ejv_d?q=80&fm=webp&w=420>
[i-g8-13]: <https://images.ctfassets.net/j22is2dtoxu1/intercom-img-3cdd73618024ab8950e30ac5/d52a31f6492c1b3b1fec1bbcc97c07cd/AD_4nXdzDpE-gfBWvrTQ87epy-HFIBZldhIjPOvtbEoWmbMHDfT0CBojbDIc3uHIDouK1G5QLc17tafodtwwjozI9OyK56OY9YCh6FPmR3MzaayL19FbP34OlZnSM_4z?q=80&fm=webp&w=390>
[i-g8-14]: <https://images.ctfassets.net/j22is2dtoxu1/intercom-img-e234e8814f49a4f008de09da/d1147568387547b5e5be21e26db2b0cc/convo_drafts.lossless.webp>
[i-g8-12]: <https://images.ctfassets.net/j22is2dtoxu1/intercom-img-5affc4bc052d8e7034e240fc/0a19be2b1c650cab5eaecd91143d9ab2/image__281_29.png?q=80&fm=webp&w=1344>
[i-g8-24]: <https://images.ctfassets.net/j22is2dtoxu1/intercom-img-15d48bb41027ab4c12d734b5/3dd58f3ea68f18ba15146724ab46ef0d/image.png?q=80&fm=webp&w=560>
[i-gp3-4]: <https://images.ctfassets.net/j22is2dtoxu1/lbas_img_AutukshWxj0EayRD0cYGpxYklKANLhVdWgoyPVor1so/0b7fb822423ea30a214fbc327747c63c/lbas_img_AutukshWxj0EayRD0cYGpxYklKANLhVdWgoyPVor1so.png?q=80&fm=webp&w=1344>
[i-g5-1]: <https://images.ctfassets.net/kftzwdyauwt9/uZHfstpnZ78qg2HQhn7m1/25db0387b0f72c0e20c933dcb01533f5/Canvas_Hero.png?w=3840&q=90&fm=webp>
[i-ag2-2]: <https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/editor-open-agent-manager.original.png>
[i-ag3-3]: <https://codelabs.developers.google.com/static/getting-started-google-antigravity/img/b7e8180a126588c8.png>
[i-ag3-10]: <https://codelabs.developers.google.com/static/getting-started-google-antigravity/img/4af558de2b857c0f.png>
[i-ag3-22]: <https://codelabs.developers.google.com/static/getting-started-google-antigravity/img/aca9b4c82b641500.png>
[i-ag3-26]: <https://codelabs.developers.google.com/static/getting-started-google-antigravity/img/6cce78a350ea33c8.png>
[i-ag3-12]: <https://codelabs.developers.google.com/static/getting-started-google-antigravity/img/4ef4a24bc276a7e1.png>
[i-t3-7]: <https://t3.codes/_astro/app-desktop.BHuzLVLF.webp>
[i-ta-1]: <https://t3.codes/docs/_astro/drag-to-settle.DO7HbE5i_CbHUQ.webp>
[i-ta-2]: <https://t3.codes/docs/_astro/right-panel.CedQnPqG_ZY8UFu.webp>
[i-th-1]: <https://github.com/pingdotgg/t3code/blob/9f6a9303565e34d63d7ec6a89b82f9ddf8db4f3e/.github/readme/hero.webp>
[i-tv-8]: <https://s3.amazonaws.com/cdn.freshdesk.com/data/helpdesk/attachments/production/43548546338/original/12r3uJb8WcjAnzueJ2pSJXj9ukF9ba0vAQ.png?1742976673>
[i-tv4-1]: <https://tvblog-static.tradingview.com/uploads/2026/10/nested-drawings-groups-4.png>
[i-tv5-2]: <https://tvblog-static.tradingview.com/uploads/2025/05/sort-your-drawings-with-ease-2.png>
[i-rv-15]: <https://images.blackmagicdesign.com/images/products/davinciresolve/overview/onesolution/carousel/edit.jpg?_v=1776043037>
[i-rv-16]: <https://images.blackmagicdesign.com/images/products/davinciresolve/overview/onesolution/carousel/color.jpg?_v=1776043036>
[i-rv-18]: <https://images.blackmagicdesign.com/images/products/davinciresolve/overview/onesolution/carousel/fairlight.jpg?_v=1776043038>
[i-rv-13]: <https://images.blackmagicdesign.com/images/products/davinciresolve/overview/onesolution/carousel/photo.jpg?_v=1776043039>
[i-sl-1]: <https://slack.zendesk.com/hc/article_attachments/44675730527507>
[i-sl-2]: <https://slack.zendesk.com/hc/article_attachments/35077718055571>
[i-sl-3]: <https://slack.zendesk.com/hc/article_attachments/32815380951827>
[i-r7-1]: <https://misc-assets.raycast.com/releases/ebfea336dc11bb5211216adb17d15ef9bd78da754e81a65ce19eef0d038bcc63.png>
[i-r6-1]: <https://misc-assets.raycast.com/releases/4c39b3164ea8ab721065f39ef351f1185700cf60ab79677dbf011f5b9ed47148.png>
[i-fl-14]: <https://framerusercontent.com/images/vlfE0Wl45bH5wBpr2Wi1iZIvdk4.webp?width=636&height=1378>
[i-fl-15]: <https://framerusercontent.com/images/vKFilLHloGY89ttxCJdrqlhQKRM.webp?width=636&height=1380>
[i-fl2-6]: <https://framerusercontent.com/images/003oQoid7uuSb15lWeIfUWiBiPY.png?width=969&height=1296>
[i-a1-2]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-iPad-App-of-the-Year-Detail_inline.jpg.large.jpg>
[i-a1-3]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-Essayist-Academic-Writing-App_big.jpg.large.jpg>
[i-a1-1]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-winner-iPhone-App-of-the-Year-Tiimo-Al-Planner-To-do_inline.jpg.large.jpg>
[i-a1-5]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-Strava_inline.jpg.large.jpg>
[i-a1-15]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-Be-My-Eyes_inline.jpg.large.jpg>
[i-a1-16]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-Focus-Friend-by-Hank-Green_inline.jpg.large.jpg>
[i-a1-17]: <https://www.apple.com/newsroom/images/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/article/Apple-App-Store-Awards-2025-StoryGraph_inline.jpg.large.jpg>
