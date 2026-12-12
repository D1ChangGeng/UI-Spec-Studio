# 用实验界面检验宪法

[产品细读](PRODUCTS.md) · [同名与返回实验](SOFTWARE.md#study) · [条文](README.md) · [执行版](../../skills/ui-spec/CONSTITUTION.md) · [来源](../evidence/v1.24.0/workspaces/sources.json)

**评审对象是把这些做法移到日常产品里会产生什么问题。** 其中有本仓库为验证焦点、动效和重试制作的示例，也有过去实验中的独立 Agent 产物。前者允许露出实验条件，后者有各自的任务约束。这次专门挑出不应被继承的地方，保留可以继承的品质。文中的改法是待检验的建议，只有明确记录的操作与测量属于实测。

[原实验画廊](../experiments/adaptive-granularity/GALLERY.md)保留了 A、B、C 的对应关系。T1 是笔记工作区，T2 是带来源的对话，T3 是卡片笔记。数字 17 和 42 来自[另一组历史实验](../experiments/default-deny/)，两套编号没有对应关系。

<a id="removal"></a>

## C13 进入任务后，把位置还给工作

### C13a 对话已经开始，页面还在自我介绍

[早期等待画面](../../docs/evidence/v1.24.0/chat-before.png)和[修过焦点与进度的画面](../../docs/evidence/v1.24.0/chat-after.png)展示了同一次等待在修复前后的差别。[原复测](../REVIEW-v1.24.0.md)确认焦点能回到输入区。第二张图里，品牌、研究说明、模式选择和历史导航仍排在第一条消息之前。问题用大块黑色显示，底部编辑区又重复同一句。用户已经提交，首屏最醒目的两处却都在讲刚才的问题。

**裁决。** 保留实际工作状态、停止、草稿和演示声明。实验开关应留在演示环境内。参照 [ChatGPT 的消息与撰写区](PRODUCTS.md#p04)，先隔离影响最大的说明，再试长回答。以下是这次实际做的删减试验。

| 原示例 | 去说明 | 去整栏 |
|---|---|---|
| [![原样，390 像素宽](../evidence/v1.24.0/workspaces/original-390.png)](../evidence/v1.24.0/workspaces/original-390.png) | [![去说明，390 像素宽](../evidence/v1.24.0/workspaces/less-copy-390.png)](../evidence/v1.24.0/workspaces/less-copy-390.png) | [![去整栏，390 像素宽](../evidence/v1.24.0/workspaces/lost-mode-390.png)](../evidence/v1.24.0/workspaces/lost-mode-390.png) |

点击图片或下表中的方案名查看原图。“消息”是第一条气泡上缘的纵坐标，“高度”是对话滚动区高度，“切换”是模式入口左缘的横坐标。单位是 CSS 像素。数值只描述这一版演示。

| 390 × 844 | 消息 | 高度 | 切换 |
|---|---:|---:|---:|
| [原样](../evidence/v1.24.0/workspaces/original-390.png) | 254 | 471 | 16 |
| [去说明](../evidence/v1.24.0/workspaces/less-copy-390.png) | 198 | 527 | 16 |
| [去整栏](../evidence/v1.24.0/workspaces/lost-mode-390.png) | 129 | 596 | 消失 |

| 1280 × 720 | 消息 | 高度 | 切换 |
|---|---:|---:|---:|
| [原样](../evidence/v1.24.0/workspaces/original-1280.png) | 215 | 399 | 1055.31 |
| [去说明](../evidence/v1.24.0/workspaces/less-copy-1280.png) | 215 | 399 | 24 |
| [去整栏](../evidence/v1.24.0/workspaces/lost-mode-1280.png) | 140.5 | 473.5 | 消失 |

**窄屏保留中间方案作为候选。** 消息区多了 56 像素，输入区上缘仍是 715。文案和切换原本上下排列。宽屏中它们本来同行，拿掉文案后没有省下一点高度，切换却从最右侧移到了左侧。**宽屏退回相同的直接删法。** 在保留两模式的比较任务里，第三种虽然多得到 125 像素的窄屏高度，却失去切换位置，也应退回。三版都没有解决提交文本与底稿视觉重复的问题。

[实测记录](../evidence/v1.24.0/workspaces/geometry.json) · [复现脚本](../../tools/probe_workspace.py) · [原示例](../../examples/product-intent/)

两轮独立打开页面，几何结果相同。Chromium 154、Linux、中文、像素比 1。先选慢响应，再关闭测试栏，输入同一问题并在发送按钮按 Enter，约 420 ms 后取样。六种条件下都找到一个进度控件，等待中与停止后焦点都在问题输入区，草稿保留。输入框、浏览器与字体条件改变时应重新测量。画面中进度指示的位置可随时间变化。这组结果不能说明阅读速度、用户偏好或可访问性是否达标。

安装与仓库原场景相同的 Playwright 和 Chromium 后，从仓库根目录运行，输出使用新目录。系统 Chromium 可再传入 `--browser-path`。

```bash
python tools/probe_workspace.py --output-dir workspace-observation
```

### C13b 书房式欢迎词占了常用目录的位置

[Fieldnote B](../../docs/experiments/adaptive-granularity/gallery/T3-B-desktop.png) 把左边整列给了 Keep an idea in view、解释和圆形标记。真正的三条笔记另起标题，挤在右边两列。[Leafnote A 窄屏](../../docs/experiments/adaptive-granularity/gallery/T1-A-mobile.png)则在标题前排了品牌、阅读密度、返回与保存、保存状态、类别和字段名。英文长标题与中文一起换行，正文只在下方露出一小段。

**退回**常驻的重复介绍。**保留**品牌字体、位置、保存保证和切回列表的路径。对照 [Notion 的两种密度](PRODUCTS.md#p02)，用首次打开、连着切换五条记录、重新进入一条未保存记录分别检查。若用户正在选阅读偏好，密度设置可以重新成为主角。

## C14 让一行信息经得住连续扫读

### C14a 整齐的卡片把辨认对象的成本留给了读者

[三张笔记](../../docs/experiments/adaptive-granularity/gallery/T3-A-desktop.png)的序号、字符数和重复存储说明都很规整。它们抢先占据的位置，却未必比笔记第一句更能区分内容。[手机长标题](../../docs/experiments/adaptive-granularity/gallery/T3-C-mobile.png)也有可能在出现区分词前就截掉题目，短题目底下还有大量空白。单帧只能确认截断，无法断言全文不可达。

**退回**把固定高度当成一致性的唯一标准。**保留**能扫到选中项的边界。参考 [Linear 的稳定列](PRODUCTS.md#p01) 与 [StoryGraph 的身份信息](PRODUCTS.md#p18)，拿两个前缀相同而结尾不同的标题测试。比较改用两行标题、相关摘要或可展开行后，能否在进入详情前选对笔记。若比较任务就是统计字数，保留字数并将它对齐。

### C14b 大标题越出色，越容易忽略经常要读的小字

[Index 42](../../docs/experiments/default-deny/reviews/T1/42-desktop-initial.png) 把窄体标题、暖色细线和低亮度表面连得很好。实际需要反复扫的正文、分类和保存操作没有得到同等照顾。[Index 17](../../docs/experiments/default-deny/reviews/T1/17-desktop-initial.png) 的行文更好读，但整体语气更弱。[历史评审](../../docs/experiments/default-deny/reviews/T1/review.zh-CN.md)记录两版列表正文分别为 12 和 16 像素，Save 分别为 11 和 14 像素。数值是该次观察，不能变成字号禁令。

**退回**用标题的完成度替小字背书。**保留**42 的标题、弱分隔和书刊感。用 [Linear 侧栏](PRODUCTS.md#p01) 的办法分别检查字形、字重和留白。把行首圆图标换成方形，把收藏图形换成实心，逐行移动焦点，再看文字有没有横跳、细笔画是否仍可辨认。

## C15 边界应该说明谁和谁一起工作

### C15a 对称的对照框也可能把选择交给旧版本

[Fieldnote 17](../../docs/experiments/default-deny/reviews/T3/screenshots/17-desktop-conflict-continuous.png) 把按钮放在各版本内。归属清楚，但长内容让两个动作落在不同高度。[Fieldnote 42](../../docs/experiments/default-deny/reviews/T3/screenshots/42-desktop-conflict-continuous.png) 集中放置动作，标题对齐，比较更紧凑。[原操作记录](../../docs/experiments/default-deny/reviews/T3/review.zh-CN.md)却发现，连续更新时 42 先提示变化，比较正文仍停在旧版，第一次选择才刷新，第二次才生效。它防住了直接采用过期内容，视觉上仍留下时间差。

**退回**正文与选择时机不一致。**保留**清楚的版本名与并排基线。借用 [Notion 逐处标出差异](PRODUCTS.md#p02) 的关系，在读到一半时让另一端再次保存，检查变更位置、版本身份和最终保存的对象。不能根据两个框等宽就判通过。

### C15b 两个返回入口，也不一定能回到要继续做的事

[Meridian B 手机来源](../../docs/experiments/adaptive-granularity/gallery/T2-B-mobile.png)上方有关闭、返回、输出状态和停止，后面才出现引用、编号和来源。[Meridian C 手机来源](../../docs/experiments/adaptive-granularity/gallery/T2-C-mobile.png)去掉了层层标题，读起来直接，却要先返回才能停止。后者的行为取自[原复核](../../docs/experiments/adaptive-granularity/reviews/T2/original/REVIEW.md.original.txt)和[条件对照](../../docs/experiments/adaptive-granularity/gallery-provenance.json)。不能仅凭图中没看见按钮就宣布停止失效。

**退回**用重复返回挤压正文，也退回让重要干预失去等价入口的过度简化。**保留**引用与原文的关系。对照 [Antigravity](PRODUCTS.md#p05) 和 [TradingView](PRODUCTS.md#p07)，先明确这个附面负责什么。在输出中打开第 2 个来源，滚到末尾后停止，再回到原段，检查焦点、草稿和阅读位置。

## C16 让回答、引文和草稿各有自己的读法

### C16a 三处同时要求读同一个段落

[Meridian C](../../docs/experiments/adaptive-granularity/gallery/T2-C-desktop.png) 里问题有浅绿底，答案中的目标段落也有浅绿底。右侧来源再用一块浅绿重复该段，并在下面排出一行大号引语。它的优点是原文对应得上，代价是同一种强调承担了“我问的”“我正在核对的”“被引用的”三种角色。

**退回**角色碰撞。**保留**段落对应和来源定位。参考 [ChatGPT 引用](PRODUCTS.md#p04) 和 [Slack 发件人](PRODUCTS.md#p09)，先让位置与文字宽度区分问答，再把选区留给当前证据。用黑白、两条相邻引文和同一来源被引用两次的情况复测。

### C16b 悬浮按钮正好坐在一句话上

[Meridian B](../../docs/experiments/adaptive-granularity/gallery/T2-B-desktop.png) 中回到最新内容的白色小按钮压在最后一个小节的文字线上。下方还有多行草稿、附件、操作和状态。这里能直接指出按钮覆盖了哪些字。看不出滚动后能否读回整句，也不能从画面推断数据丢失。[旧评审](../../docs/experiments/adaptive-granularity/reviews/T2/original/REVIEW.md.original.txt)还记录了此版回到最新内容时可能对准预留空白。

**退回**让读者靠滚动躲开操作。**保留**主动回到最新和草稿。对照 [T3 Code 的输入与正文](PRODUCTS.md#p06)，先试把临时动作停靠在不遮字的区域。草稿从一行长成多行，软键盘出现，向上读一个段落，再返回最新，逐步核对最后一整行与光标。局部浮层可以保留，前提是没有截断要读的关系。

## C17 长任务需要告诉人何时该接手

### C17a 局部进度有效，状态语言仍显得互相打架

[修订的保存页](../../docs/evidence/v1.24.0/save-after.png)同时出现“保存笔记”“仅保存在当前浏览器”“正在保存到此浏览器”“最近保存”“还没有保存的笔记”。这几句可以全部属实。问题是首次慢写期间，位置、动作、过程、历史和空状态反复使用同一个词。最抢眼的空结果没有解释它是在说上一次还是这一次。

**退回**让人自行推断时序。**保留**进度、写入范围和焦点。参考 [Claude Code 的动作与下级结果](PRODUCTS.md#p03)，把当前动作留在按钮附近，把“此前没有记录”交给历史区。[另一个示例](../../docs/evidence/v1.24.0/temporal-collection.png)明确提示新版仍在保存，下面是此前版本。第一次写入、写入中又编辑和一次失败都要分别检查。

### C17b 长等待、最新结果和旧记录混成同一个状态

[Fieldnote 17 的失败页](../../docs/experiments/default-deny/reviews/T3/screenshots/17-mobile-save-failure.png)里，保存、红色错误、重试和下方“已保存”的旧记录从上往下排。正确的恢复入口已经存在。窄屏下若只扫状态词，仍可能把旧成功当成刚才的成功。这是风险判断，原实验没有证明用户真的误读。

**退回**把一条没有对象的成功提示复用到全部工作。**保留**旧记录和重试。参照 [T3 Code 的任务归属](PRODUCTS.md#p06) 与 [Tiimo 的结果行](PRODUCTS.md#p14)，将旧版本时间或标题和已存状态绑定。给新旧内容相同标题再制造一次失败，检查重试目标和实际保存的正文。单按钮短写无需照搬完整作业面板。

## C18 让风格进入第二个状态

### C18a 换掉题目，封面还剩什么

[早期 Fieldnote](../../docs/experiments/default-deny/reviews/T2/sample-17-desktop-initial.png) 用暖纸色、细衬线和轨道状图形建立研究卡的气质。[后来的深色保存示例](../../docs/evidence/v1.24.0/temporal-after.png)也有相近的圆形语言。两张图来自不同实验。圆形是否对应内容或进度，仅凭这些帧无从确认。若把同一图形平铺到所有知识条目，它就难以帮助辨认具体对象。

**退回**把装饰当作数据或让它替代真正的内容识别。**保留**作品的节奏和纯粹的品牌插画。比较 [Flighty 的地图与纪念册](PRODUCTS.md#p11) 和 [Focus Friend 的角色](PRODUCTS.md#p17)。换三个题材，观察卡背、已存列表和无图状态。一个统一标志只负责品牌也完全成立，区分条目的责任应由别处承担。

### C18b 一套气质不必配一套固定版式

[Leafnote B](../../docs/experiments/adaptive-granularity/gallery/T1-B-desktop.png) 把一条真实笔记放进克制的编辑列。[Fieldnote B](../../docs/experiments/adaptive-granularity/gallery/T3-B-desktop.png) 却在需要快速找到笔记的目录里给宣传语整列空间。两者都有墨绿、纸色和衬线标题。若只学配色和圆角，无法判断哪一处留白值得保留。[另一份笔记编辑页](../../docs/experiments/adaptive-granularity/gallery/T1-A-desktop.png)里，长双语标题、长标签和焦点框又在竞争相同的窄列。

**退回**用相同的留白比例证明属于同一品牌。**保留**稳定的字形气质、图标与选择状态。对照 [DaVinci Resolve 的模式变化](PRODUCTS.md#p08) 与 [Strava 的完赛奖励](PRODUCTS.md#p15)，分别检查查找、沉浸阅读和完成时刻的主次。试着拿掉产品标志，指出还有哪一种持续可见的排版、选中或反馈细节值得认领。

## 这次复核怎样改变判断

- 上轮用作恢复正例的保存页，这次在状态语言上被退回。两个结论可以同时保留。修好了键盘焦点也不免除视觉评审。
- 窄屏多出的面积是可测量的。是否值得暂时隐去说明，要回到第一次使用和重复使用的区别。直接把整栏删掉已经损害模式切换。
- 没有为原实验的产品重新排总名次，也没有改写冻结的评审。后续审美比较应保持任务、数据和视口相近，先给评审看界面和请求，独立记录识别出的关系与修复，再公开这些结论。
