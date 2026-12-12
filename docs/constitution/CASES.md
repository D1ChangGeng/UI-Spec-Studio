# 设计宪法的 48 组对照与 12 道反例

先读[裁决依据与取舍](README.md)，或直接打开[安装版宪法](../../skills/ui-spec/CONSTITUTION.md)。每组只比较一个关系。“应当质疑的处理”指出失败、风险或证据不足的具体片段。“可借鉴的处理”只说明值得保留的局部优点。部分案例来自同一张图的左右对比，也有跨研究配对。不能仅凭并列关系推断转化率或产品优劣。

名称指向原文，“原图”指向当时查阅的公开配图。档案链接指向仓库原始截图或研究记录。对照用语由本次评审归纳。历史页面、厂商样张与教学改稿均不代表产品现状。

- **研** 表示带有用户观察或实验的资料。具体结论以该段原文为限，配图也可能只是作者举例。
- **析** 表示专家分析或案例档案。投诉或历史报道不等于本次实测或司法裁定。
- **例** 表示公开规范中的教学示例。**述** 表示团队自己的设计复盘。**展** 表示获奖展示或生成样张，仅作视觉观察。
- **档** 表示项目留存的证据。图像能显示外观，键盘、重试与持久化结论要看相应的行为证据。

[反例复核](#counterexamples) · [来源与文件指纹](../evidence/v1.24.0/constitution-sources.json) · [保存与重试的复现条件](../REVIEW-v1.24.0.md)

## C01 不能用虚构的内容制造完成感

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C01a | 展·[TaskFlow 展示页][s-cla] [原图][f-cla-4] 把空白渐变窗口命名为 Dashboard Preview，读者仍看不到一次项目管理操作。 | 展·[Play 编辑器][s-an25] [原图][f-an25-3] 项目树、画布、属性栏围住同一个作品，读者能判断工具在编辑什么。 | 许诺产品演示时换成经许可的实际界面或明确标注的概念稿。纯品牌海报可以不演示。遮掉标题后指出产品证据。 |
| C01b | 析·[Hurrify 倒计时][s-dkfake-urgency] [原图][f-dkfake-urgency-1] 档案描述能制造虚假截止的组件。单看数字跳动不能断定期限真假。 | 展·[Lumy 日照表盘][s-ans] [原图][f-ans-4] 数字与日出事件、弧线的位置对应。图能说明时间的含义，不能验证计算准确性。 | 时间必须有业务来源。核查刷新、时区切换和过期后的结果。倒数视觉本身无罪。 |
| C01c | 析·[兑换按钮][s-p1] [原图][f-p1-5] 让用户自己避免第二次点击，没有说明第一次是否被接收。 | 档·[本仓库保存示例](../../docs/evidence/v1.24.0/save-after.png) 未知完成量时展示局部不定进度，实际提交入口防重。 | 只有测得总量才报百分比。按两次并断开响应，核对真实效果。不能从按钮样式推断防重生效。 |
| C01d | 展·[Momentum 概念页][s-cla] [原图][f-cla-5] 大字构图有张力，顶部“10,000+”团队背书没有随图提供出处。不能从样张推定真实背书。 | 例·[签证步骤示例][s-govp] [原图][f-govp-10] 费用、申请动作与办理条件相邻，可逐项核对。示意数字同样不能移植为现行报价。 | 概念稿允许清晰标明的样例。交付实用产品前逐项核验金额、评价、人数与来源，无法核实就去掉主张。 |

## C02 不借视觉层级左右知情选择

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C02a | 析·[Tesla 历史购买页][s-dkvisual-interference] [原图][f-dkvisual-interference-1] 付款动作强烈，涉及退款限制的说明沉在黑底低对比区。 | 析·[Mailchimp 删除清单][s-nnc] [原图][f-nnc-6] 在操作前明确清单、人数与后果，重要警告单独成组。 | 对不可逆操作，让用户在点击前读出对象与损失。可撤销的低风险动作不必照搬输入确认。 |
| C02b | 析·[Ryanair 历史投保流程][s-dktrick-wording] [原图][f-dktrick-wording-1] 拒绝保险的选项藏在国家列表中，选择的含义与控件分类不符。 | 例·[GOV.UK 分支步骤][s-govp] [原图][f-govp-8] 两种上报路径通过显眼的“或”相连，没有暗示必须先做一条。 | 找出不购买、拒绝或另一条合法路径。不要强迫用户猜一项看似无关的选项。 |
| C02c | 研·[Sephora 移动结账][s-bm1] [原图][f-bm1-8] 访客入口挤到两种账户操作下方，样式弱如附注。 | 研·[Power.dk][s-bm1] [原图][f-bm1-10] 新顾客区直接提供访客结账，测试参与者容易找到。 | 按首次访客走一遍。若确实需要实名，提前说明原因，不能伪造不存在的访客选项。 |
| C02d | 研·[Bose 音箱折扣][s-bm10] [原图][f-bm10-17] 用户不知道额外百分比是否已计入当前价格。 | 研·[Musician’s Friend 吉他][s-bm10] [原图][f-bm10-19] 一处呈现折扣金额，和成交价直接对应。 | 核对折扣、门槛、续费与合计。重复强调同一优惠不得造成可叠加的印象。 |

## C03 不让用户失去操作、反馈或恢复路径

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C03a | 档·[原笔记页](../../docs/evidence/v1.24.0/save-before.png) 慢保存仅剩文字，触发按钮禁用后键盘焦点落到文档。 | 档·[修订笔记页](../../docs/evidence/v1.24.0/save-after.png) 焦点环与局部反馈并存，写入时用户仍可编辑。 | 按 Enter 后在等待中和结束后各查一次焦点，再核对写入快照和新草稿。即时操作允许直接给结果。 |
| C03b | 档·[P17 对话停止](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-02/raw/BLIND-REVIEW-COHORT-02.md.txt) 原评审中停止确实生效，但焦点回到 BODY，目标复查用了 12 次 Tab 才回输入框。 | 档·[P04 对话停止](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-02/raw/BLIND-REVIEW-COHORT-02.md.txt) 同组任务中，停止后能回到输入区继续工作。 | 停止、删除、弹窗关闭时验证下一按键的去向。原触发器消失时须给出合乎任务的落点。 |
| C03c | 研·[Fandango 地点][s-bm9] [原图][f-bm9-6] 输入 Houston 后格式线索消失，报错仍无法判断该填什么。 | 研·[持久标签示例][s-bm9] [原图][f-bm9-8] 邮箱和传真字段保留独立标签，输入框内提示只承担示例作用。 | 让自动填充、错误和键盘同时出现。仍能说清每个值属于哪个字段，怎样改正。 |
| C03d | 研·[Etsy 地址][s-bm14] [原图][f-bm14-13] 街道刚开始输入就被判错，正常编辑被表现成失败。 | 研·[Wayfair 校验][s-bm14] [原图][f-bm14-11] 测试中错位的号码在继续前就能修正。 | 分别测试半输入、离开、纠正和重新提交。纠正后过期的红色提示同样属于误导，参看 研·[L.L.Bean][s-bm14] [原图][f-bm14-20]。 |

## C04 不能让通用外壳占据主角位置

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C04a | 析·[Williams Sonoma 移动首页][s-uxt] [原图][f-uxt-2] 导航、配送、优惠、促销连续堆叠，商品被推到下缘，多条开场白都要求先读。 | 析·[Hipcamp][s-uxt] [原图][f-uxt-6] 主标题引向地点和日期搜索，帐篷视角把“去哪里”变成具体场景。 | 首屏讲清一件事或建立明确的浏览方式。移除一段促销，看找商品和理解承诺是否更容易。 |
| C04b | 研·[GAP 轮播首张][s-bm3] [原图][f-bm3-3] 品牌名和拼贴抢眼，却难判断此页推荐什么。 | 研·[Overstock 活动首张][s-bm3] [原图][f-bm3-4] 红色块、折扣字和商品图共同指向促销。 | 停止轮播，只看第一帧能否知道跳转内容。气氛型封面成立的前提是没有把必需信息寄托在下一帧。 |
| C04c | 展·[生成的空任务页][s-cla] [原图][f-cla-12] 大块渐变围住小白框，零值统计和筛选占据新建任务前的注意力。 | 析·[MindNode 教学][s-nnmobile] [原图][f-nnmobile-15] 通过创建节点和添加想法推进首次使用，学习过程就发生在工作对象上。 | 在零数据与已有数据两种情况下检查首项工作。不要把空表盘、介绍墙和无关欢迎词当成任务。 |
| C04d | 述·[Linear 旧侧栏][s-lin3] [原图][f-lin3-3] 进入任务后，持续醒目的侧栏仍与内容区争夺注意力。 | 述·[Linear 新侧栏][s-lin3] [原图][f-lin3-3] 降低常驻标签亮度，保留选中态和图标间距。另见 述·[紧凑标签栏][s-lin3] [原图][f-lin3-5]。 | 进入详情后重新看整屏。导航是主任务的目录页可以反过来突出导航，不能一律把它做暗。 |

## C05 不把每个元素都变成重点

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C05a | 例·[三枚强按钮][s-ant1] [原图][f-ant1-2] 同一组的三个动作拥有相同高强调，主路径消失。 | 例·[有主次的动作组][s-ant1] [原图][f-ant1-1] 关键动作突出，辅助项留在同组。反过来，例·[审批通过与驳回][s-ant1] [原图][f-ant1-3] 同权更中立。 | 先确定是否真的有主次。不能为达到“唯一主按钮”而替用户站队。 |
| C05b | 析·[仪表盘左例][s-nncomplex] [原图][f-nncomplex-9] 每个数字旁的大图标都在争夺第一眼，重复解释金额。 | 析·[右例][s-nncomplex] [原图][f-nncomplex-9] 数值与单位承担主要对比，标签较轻。例·[总分示例][s-ant1] [原图][f-ant1-4] 还区分总量和状态分项。 | 看能否直接比较数值。保留能加速辨认的图标，拿掉每个数字前的装饰徽章再对照。 |
| C05c | 研·[B&H Photo][s-bm5] [原图][f-bm5-6] 账户卡片用大量商品图片区分入口，查找管理动作时要逐块解码。 | 研·[REI][s-bm5] [原图][f-bm5-5] 朴素但稳定的分组让测试者迅速找到入口。研·[Crutchfield][s-bm5] [原图][f-bm5-8] 则把最近订单有意放大。 | 重复卡片适合平行选择。确有优先级的例外可以跨列。用一项低频操作和一项高频操作分别查找。 |
| C05d | 析·[NOAA Weather][s-nnmobile] [原图][f-nnmobile-11] 同屏教学箭头和手势图几乎占满地图，首次使用时很难判断先做什么。 | 析·[Any.do][s-nnmobile] [原图][f-nnmobile-8] 主题个性化留到设置里。析·[权限配置][s-nncomplex] [原图][f-nncomplex-7] 只在选定共享条件后展示下级设置。 | 不要让可选教学抢占首次任务。反向检查后置功能是否仍能被发现，必要风险提示必须提前出现。 |

## C06 不制造错误的归属关系

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C06a | 析·[Food Network 旧网格][s-nncommon] [原图][f-nncommon-8] 为每个标题预留多行后，短标题下留出相同空洞，署名可能看似属于下一张图。 | 析·[调整后的网格][s-nncommon] [原图][f-nncommon-8] 共同底色与边界把图片、标题、评分和作者绑定。 | 同时放一行和三行标题，再问评分属于哪道菜。边界有时正是修复手段。 |
| C06b | 析·[加州就业服务表单][s-nngestalt] [原图][f-nngestalt-7] Add 挨着翻页和取消按钮，离被添加的内容远。 | 析·[Shopify 结账][s-uxt] [原图][f-uxt-8] 标签、输入与说明形成局部组，交易摘要另列。 | 模糊文字看分组，再恢复文字看实际归属。整页提交可以固定，局部操作仍须明确作用对象。 |
| C06c | 例·[错开起点的段落][s-ant3] [原图][f-ant3-2] 标题和正文出现两个相近却无意义的左边界，连续阅读反复重新定位。 | 例·[共享起点][s-ant3] [原图][f-ant3-1] 文字沿一条边进入。例·[中文表单][s-ant3] [原图][f-ant3-3] 不同字数的字段保留清楚的输入起点。 | 区分意外漂移和有意悬挂。保留能表现引语、注释或层级的偏移，并检查多行和中英文混排。 |
| C06d | 析·[Backcountry 原筛选][s-nncommon] [原图][f-nncommon-10] 每个组已有自己的框，标题、间距与边界承担相近职责。 | 析·[同图右侧改稿][s-nncommon] [原图][f-nncommon-10] 去掉重复围栏后仍能辨认分组。对照 析·[Food Network][s-nncommon] [原图][f-nncommon-8]，那里的围栏解决了真歧义。 | 试删最外一层。若分组未变且空间更好用就删。若边界标明选区、滚动范围、独立任务或归属，就保留。 |

## C07 不让比较退化为逐项记忆

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C07a | 研·[Office Depot 笔记本列表][s-bm11] [原图][f-bm11-11] 参数混入长串文案，参与者难以扫读。 | 研·[Staples][s-bm11] [原图][f-bm11-8] 把操作系统、显卡、内存等放到稳定位置。研·[HP][s-bm11] [原图][f-bm11-9] 用同序的短列表解决同一问题。 | 换入缺失值、长型号与不同单位。横向比较时仍能找到同一属性，缺项不能让后面的值顶上来。 |
| C07b | 例·[错位金额列][s-ant3] [原图][f-ant3-5] 正负数的末端不齐，长数字打断量级比较。 | 例·[对齐金额列][s-ant3] [原图][f-ant3-4] 金额沿共同边界排列，符号和小数位可扫读。 | 加入负数、零、不同精度和货币单位。按需要对齐小数点或换用等宽数字，不要让整页正文也变等宽。 |
| C07c | 例·[近似扇区][s-charts] [原图][f-charts-7] 通过角度判断两个相近类别谁更大，差值难读。 | 例·[同值条形图][s-charts] [原图][f-charts-7] 共享基线让末端可比较。长类别名还可参考 例·[横条改稿][s-charts] [原图][f-charts-2]。 | 先说清用户在判断占比还是微小差距。用最接近的一对验证，不能为了视觉新鲜感牺牲真实量级。 |
| C07d | 例·[八条交叠的线][s-charts] [原图][f-charts-16] 关注对象在多次交叉中难以追踪。 | 例·[同尺度小图][s-charts] [原图][f-charts-17] 适合逐个看走势。例·[突出英国一条线][s-charts] [原图][f-charts-18] 适合与其余序列对照。 | 换问题就应允许换图。先找指定曲线，再比较整体趋势。检查统一尺度、标签、非颜色线索和缺失区间。 |

## C08 不用默认字级填满所有角色

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C08a | 展·[生成的技术博客][s-cla] [原图][f-cla-6] 渐变顶栏、标签、作者框和通用代码配图同时争抢文章入口，正文节奏不突出。 | 展·[同题编辑风格稿][s-cla] [原图][f-cla-7] 栏目、标题、作者分界、首字和正文构成有节奏的阅读顺序。 | 用相同标题和实际文章再比。借用编辑层级，不能仅凭换成衬线体就宣告更好。两张样张的文案并不相同。 |
| C08b | 展·[生成的管理表][s-cla] [原图][f-cla-1] 细小表头、鲜艳按钮组和大块外围色占据视线，逐行读名字费力。 | 展·[另一生成稿][s-cla] [原图][f-cla-2] 数字、姓名和次要标识分层，行内工具退到后方。淡文字和图标识别仍需单查。 | 展示字体可用于短标题。密集数据要检验数字、脚本覆盖和长姓名，不能用降低必要文字的可读性换取精致感。 |
| C08c | 档·[Index 42](../../docs/experiments/default-deny/reviews/T1/42-desktop-initial.png) 优雅的窄体标题建立编辑气质，列表小字的阅读代价却高于另一个方案。 | 档·[Index 17](../../docs/experiments/default-deny/reviews/T1/17-desktop-initial.png) 同类条目有更大的阅读字号。档·[原评审](../../docs/experiments/default-deny/GALLERY.md) 仍认为 42 的整体编辑风格更连贯。 | 保留大标题的性格，独立修正重复阅读层。拿较长标题和手机正文检查，拒绝给整套方案颁一个总冠军。 |
| C08d | 研·[Crate&Barrel][s-bm10] [原图][f-bm10-18] 顶部优惠与商品下方的优惠重复醒目，形成两份承诺的错觉。 | 研·[Caraway][s-bm10] [原图][f-bm10-7] 价格紧靠购买信息，测试者立即报出金额。研·[Sephora][s-bm10] [原图][f-bm10-11] 小字号也能借字重分工。 | 让读者报出最终金额及条件。只有在邻近文字可读、层级关系稳定时，克制的小标题才有意义。 |

## C09 不让素材顶替内容

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C09a | 研·[Nordstrom 背包][s-bm4] [原图][f-bm4-7] 白底和多角度展示仍不能让参与者判断背包有多大。 | 研·[Patagonia][s-bm4] [原图][f-bm4-8] 上身图提供尺度。研·[Bose][s-bm4] [原图][f-bm4-13] 用手掌说明音箱大小。 | 把问题换成“背在身上有多大”。提供可信的尺度与尺寸，不能靠统一裁切伪造大小。看细节时白底特写仍有价值。 |
| C09b | 研·[Yale 管理学院][s-h1] [原图][f-h1-3] 眼动示例中的课堂照几乎无人关注，即使照片可能真实。 | 研·[ExtremeTech][s-h1] [原图][f-h1-5] 涉及讨论内容的接口面板特写获得实际注视。研·[书架与电视][s-h1] [原图][f-h1-4] 也显示缩略图价值随品类而变。 | 先说出图像独有的信息或情绪作用。若通用配图只把正文挤下去，就更换、缩小或移除。眼动不能证明情感价值为零。 |
| C09c | 研·[Toys’R’Us][s-bm2] [原图][f-bm2-4] 列表上方的精选横幅被多名参与者误认为筛选器。 | 研·[John Lewis 外套][s-bm8] [原图][f-bm8-14] 已选择的筛选条件与对应控件紧邻，有可识别的移除标记。 | 比较图内文字与真实控件的外观和位置。不能画出假按钮，也不能把唯一的必需入口藏在广告样的横幅中。 |
| C09d | 析·[Spire 原横幅][s-tk] [原图][f-tk-2] 白字压在亮暗混杂的背景上，笔画局部消失。 | 析·[NN/g 改稿][s-tk] [原图][f-tk-3] 在文字后局部压暗，保留其他区域的明暗。析·[家居示例][s-tk] [原图][f-tk-5] 则改字色并移动文字。 | 检查最坏裁切、夜间主题和动图最亮帧。可移动标题或换构图，无须给每张图片蒙同一层黑。 |

## C10 不把可操作性做成猜谜

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C10a | 研·[Priceline 弱提示版][s-nnflat] [原图][f-nnflat-3] 出发时间筛选任务的注视更分散。 | 研·[同题强提示版][s-nnflat] [原图][f-nnflat-3] 注视更集中在目标区域。研·[Ally Bank][s-nnflat] [原图][f-nnflat-10] 却是该实验中两版注视模式相近的一组。 | 让人指出哪里能操作，再用键盘与触控验证。不得从这项实验推出所有链接都必须立体或全靠颜色。 |
| C10b | 例·[Carbon 反例][s-c2] [原图][f-c2-19] 整块可点的卡片内部又塞两个不同目的地，点击归属冲突。 | 例·[单目的地卡片][s-c2] [原图][f-c2-16] 一个清晰的去向。多目的地可以用非交互容器内的独立链接，参看 研·[Overstock][s-bm5] [原图][f-bm5-4]。 | 逐个点标题、空白、子操作并遍历焦点。一次操作只能触发预期目标，不能靠嵌套链接碰运气。 |
| C10c | 研·[Adidas 尺码][s-bm12] [原图][f-bm12-8] 下拉选择被忽略，用户加购后才遇到缺尺码报错。 | 研·[Under Armour][s-bm12] [原图][f-bm12-11] 可直接查看尺码和可用状态。研·[Old Navy][s-bm12] [原图][f-bm12-17] 把类型和具体尺码拆开。 | 短选项优先直接比较。上百种规格则试可搜索控件，验证缺货、键盘移动和返回后选中项。 |
| C10d | 研·[Newegg][s-bm3] [原图][f-bm3-8] 控件和深色海报融在一起，难以找到如何控制切换。 | 研·[Sears][s-bm3] [原图][f-bm3-10] 两侧手动控件显眼。研·[H&M][s-bm3] [原图][f-bm3-17] 纵向静态段落把决定权留给读者。 | 先测试停、回看与聚焦。确实需要自动播放才使用，必要内容必须另有可达路径。 |

## C11 不以装饰取代一致的视觉语言

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C11a | 述·[Stripe 旧色阶][s-stripe2] [原图][f-stripe2-3] 同档不同色相放在白底，文字对比有的低至 3.2，有的超过 6。 | 述·[重新校准的色阶][s-stripe2] [原图][f-stripe2-14] 针对目标背景使这一组文字色的对比更接近。述·[徽标样例][s-stripe2] [原图][f-stripe2-15] 显示实际应用。 | 不要按 HSL 数字等距就判定色阶一致。回到实际背景检查浅、深、选中、警告和禁用的可辨性。 |
| C11b | 析·[Uber Eats][s-nncol] [原图][f-nncol-6] 橙色背景上的绿色标记产生视觉振动，表面符合配色比例也没有解决局部可读性。 | 析·[The Noun Project][s-uxt] [原图][f-uxt-4] 明亮搜索框从深色图形阵列中立即分离。析·[MoMA][s-uxt] [原图][f-uxt-3] 以强烈色块承载展览内容。 | 用局部相邻关系判断，不用色相禁令。彩色本身可以是主题，仍须能辨别文字和操作。 |
| C11c | 述·[Linear 分隔线多的一侧][s-lin3] [原图][f-lin3-7] 常驻横线与信息行竞争，标签、筛选、列表都像同一级。 | 述·[线条较少的一侧][s-lin3] [原图][f-lin3-7] 借助间距和更轻的边界区分结构。述·[侧栏对齐图][s-lin] [原图][f-lin-17] 显示图标、文本与快捷键的参照线。 | 检查同类弹层、菜单和列表的线宽、字面、深度与焦点。移除描边后若分组消失，应保留有功能的边界。 |
| C11d | 研·[Best Buy 账户][s-bm5] [原图][f-bm5-3] 同类管理入口有时是底栏、有时是正文链接，用户不得不重新辨认。 | 研·[Overstock 账户][s-bm5] [原图][f-bm5-4] 以稳定标题和动作位置复用同一语法。展·[NYT Games][s-anhr] [原图][f-anhr-3] 颜色各异也能维持可识别的游戏入口。 | 逐个替换真实标题、图标和状态。不要把不同来源组件原样拼在一起。允许内容变奏，操作的含义应稳定。 |

## C12 不允许静帧过关而过程失效

| 编号 | 应当质疑的处理 | 可借鉴的处理 | 如何裁决与复测 |
|---|---|---|---|
| C12a | 档·[P10 对话流](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-01/raw/BLIND-REVIEW.md.txt) 流式回复期间，看似存在的“返回最新”不能稳定到达并跟随新内容。 | 档·[P09 对话流](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-01/raw/BLIND-REVIEW.md.txt) 评审能打断阅读、离开底部，再主动回到最新内容。 | 边输出边回读，手动返回再让内容增长。不得在用户阅读历史时强制滚到底部。 |
| C12b | 档·[翻面卡片原版](../../docs/experiments/observable-execution/continuations/T2-k2/review/captures/original-mobile-early-shifttab.png) 翻转刚开始按 Shift+Tab，键盘已进入肉眼还看不到的背面。 | 档·[同一操作修订版](../../docs/experiments/observable-execution/continuations/T2-k2/review/captures/fixed-mobile-early-shifttab.png) 交接期间焦点留在可见控件。档·[轨迹报告](../../docs/experiments/observable-execution/continuations/T2-k2/review/review.md) 还区分了反向操作和视觉采样局限。 | 在中断、反转、减少动态效果下逐段检查可见面、点击面、焦点和辅助技术暴露的一致性。 |
| C12c | 档·[P16 设置](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-01/raw/BLIND-REVIEW.md.txt) 390 像素宽度展开导航后挤走表单，长值仍被单行截断。 | 档·[P03 设置](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-01/raw/BLIND-REVIEW.md.txt) 有名称的折叠入口把位置让给表单，长双语值在窄屏换行。 | 在真实的长值和放大条件下检查首项操作。不能只缩字号或全局隐藏横向溢出。必要二维内容可以局部滚动。 |
| C12d | 析·[Wayfair 连续弹窗][s-p3] [原图][f-p3-7] 已选收藏夹后又出现一层邀请好友的提示，任务被再次打断。 | 析·[Gmail 写信][s-p3] [原图][f-p3-11] 非模态草稿允许同时查邮件。析·[漏附件提醒][s-p3] [原图][f-p3-3] 在发送前阻止有代价的错误，模态有理由。 | 追踪打开、取消、提交、返回。只有决策必须先解决时才阻塞，保留原输入和可预期的焦点。 |

<a id="counterexamples"></a>

## 用相似外观挑战条款

这些是同一次研究中额外选择的边界题，用来找出过宽的禁令。每行标出主要受检条款。来源记录用 X01 至 X12 指向对应的题目。部分题目横跨多个条款，例如等待同时涉及 C01 的真实进度和 C03 的操作恢复。这里没有开展独立盲测或模型实测。

| 条款 | 过宽的判断 | 证据 | 本次裁决和仍需检验的部分 |
|---|---|---|---|
| C01 | 只靠静态文案能证明进度吗 | 析·[静态 Loading][s-p1] [原图][f-p1-4] 没有表示过程是否仍活着。析·[LinkedIn 初次加载][s-p2] [原图][f-p2-2] 预示内容结构。档·[已保存视图](../../docs/evidence/v1.24.0/temporal-collection.png) 则保留旧快照。 | 退回单独的静态等待。即时结果或减少动态效果下，明确的状态变化和可操作的恢复可替代动画。已有效的内容不应被整页骨架覆盖。 |
| C02 | 所有促销都应该缩小吗 | 研·[Best Buy][s-bm5] [原图][f-bm5-7] 申请信用卡广告摆在持卡人管理入口之前，参与者对这种混淆明确表示反感。 | 退回入口混淆。活动落地页仍可大幅展示同一促销。把任务改成“管理已有账户”，检查读者是否进入申请流程。 |
| C03 | 同样截到半张表就应同判吗 | 档·[P13](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-01/raw/BLIND-REVIEW.md.txt) 窄屏整页溢出，未证明可恢复末列。档·[P12](../../docs/evidence/v1.20.0/session-study/review/recovered-reviewer/cohort-02/raw/BLIND-REVIEW-COHORT-02.md.txt) 约 483 像素的表放入约 318 像素的局部滚动容器，旧评审实际平移到了末列。 | P13 退回整页溢出，末列是否绝对不可达仍未知。P12 保留局部滚动，检查发现性和键盘路径。不能凭两张近似截图作相同结论。 |
| C04 | 实用产品一定需要一幅大主图吗 | 展·[Moises 和弦矩阵][s-ans] [原图][f-ans-2] 重复格子承载音乐结构。展·[F1 TV][s-ans] [原图][f-ans-5] 路线与名次并置。展·[Flighty][s-an23] [原图][f-an23-6] 位置和航班异常占据主要视野。 | 都应保留各自工作对象。不能用欢迎图替换矩阵，也不能从电视宣传图推断实际观看距离和遥控器体验。 |
| C05 | 只允许一个吸睛区域吗 | 展·[Procreate Dreams][s-anhr] [原图][f-anhr-6] 主画面与时间轴需要同时可见，其中一个是结果，另一个是改变结果的手段。 | 保留双中心，按操作关系给两者分配面积。压暗时间轴后若不能定位当前帧，恢复它的可辨性。图中能观察到分工，具体编辑结果待实测。 |
| C06 | 移动端要不要消灭胶囊标签 | 研·[John Lewis 电视筛选][s-bm8] [原图][f-bm8-20] 可移除条件完整排列。研·[Wayfair][s-bm8] [原图][f-bm8-16] 窄屏最后一项局部露出。 | 保留表达可撤销状态的标签。后一张图只能说明有截断，滑动和键盘能否恢复仍待操作，不能直接判死刑。 |
| C07 | 折线图纵轴必须从零开始吗 | 例·[接种率全轴图][s-charts] [原图][f-charts-20] 与 例·[有断轴、目标线和注释的改稿][s-charts] [原图][f-charts-21] 对照，后者更容易看出下降时段。 | 有条件保留非零折线范围，明确范围与变化幅度。不能把同样处理机械迁移到以长度编码绝对量的柱图。 |
| C08 | 精致一定意味着少字和克制吗 | 析·[Craigslist][s-nnbrutalism] [原图][f-nnbrutalism-3] 链接密度极高，目录按类别成列。展·[Bears Gratitude][s-anhr] [原图][f-anhr-2] 插画、暖纸色和正文形成私人阅读感。 | 保留两者的不同语气。前者核查能否扫到指定类别，后者核查长文与大字号。图像不能证明二者所有文字都已合规。 |
| C09 | 装饰是否都要删 | 析·[The Aesthetics of Joy][s-ux] [原图][f-ux-6] 彩球装置本身就是文章主题。展·[DailyArt][s-ans] [原图][f-ans-13] 让画作先于解释。展·[PBJ][s-an25] [原图][f-an25-4] 以剪贴、字块和画面建立叙事。 | 保留有表达作用的装饰。遮掉这一层若失去作品、语气或叙事，就不是冗余。正文和必要控制仍应可辨。 |
| C10 | 悬停前工具不可见就一定失败吗 | 例·[行内编辑示意][s-ant7] [原图][f-ant7-2] 悬停后出现操作可减少重复噪声，但静图无法证明别的输入方式也能操作。 | 暂不认定可交付。用键盘聚焦该行，再在触屏上执行相同动作。没有等价入口时退回实现，有入口则可保留克制的常态。 |
| C11 | 紫色渐变加发光能直接否决吗 | 展·[Rooms][s-anhr] [原图][f-anhr-12] 光晕托起中央房间模型，场景比周边工具突出。展·[霓虹街机概念][s-op2] [原图][f-op2-1] 与 展·[粉彩概念][s-op2] [原图][f-op2-2] 保留相似骨架，色彩承担不同情绪。 | 允许有任务或表达依据的风格。换色不等于提出了另一种信息结构，仍须检验字的边缘、主题和真实内容。 |
| C12 | 同一张图在手机上缩小是否足够 | 述·[Datawrapper 注释][s-data3] [原图][f-data3-2] 宽版注释放在图中，窄版用索引把详细文字移至图下。析·[惠灵顿市议会][s-nngestalt] [原图][f-nngestalt-4] 平板把搜索移到工具组。 | 保留主动重排。分别核对窄屏索引与数据点是否仍对应、搜索是否仍易找。不要要求每个细节原位缩放。 |

[s-an23]: <https://www.apple.com/newsroom/2023/06/apple-announces-winners-of-the-2023-apple-design-awards/>
[s-an25]: <https://www.apple.com/newsroom/2025/06/apple-unveils-winners-and-finalists-of-the-2025-apple-design-awards/>
[s-anhr]: <https://www.apple.com/newsroom/2024/06/apple-announces-winners-of-the-2024-apple-design-awards/>
[s-ans]: <https://www.apple.com/newsroom/2024/12/apple-honors-2024-app-store-award-winners/>
[s-ant1]: <https://github.com/ant-design/ant-design/blob/master/docs/spec/contrast.zh-CN.md>
[s-ant3]: <https://github.com/ant-design/ant-design/blob/master/docs/spec/alignment.zh-CN.md>
[s-ant7]: <https://github.com/ant-design/ant-design/blob/master/docs/spec/lightweight.zh-CN.md>
[s-bm1]: <https://baymard.com/research-articles/make-guest-checkout-prominent>
[s-bm10]: <https://baymard.com/research-articles/product-page-price-discounts>
[s-bm11]: <https://baymard.com/research-articles/list-item-design-ecommerce>
[s-bm12]: <https://baymard.com/research-articles/use-buttons-for-size-selection>
[s-bm14]: <https://baymard.com/research-articles/inline-form-validation>
[s-bm2]: <https://baymard.com/research-articles/avoid-these-ecommerce-graphics>
[s-bm3]: <https://baymard.com/research-articles/homepage-carousel>
[s-bm4]: <https://baymard.com/research-articles/in-scale-product-images>
[s-bm5]: <https://baymard.com/research-articles/cards-dashboard-layout>
[s-bm8]: <https://baymard.com/research-articles/how-to-design-applied-filters>
[s-bm9]: <https://baymard.com/research-articles/mobile-forms-avoid-inline-labels>
[s-c2]: <https://carbondesignsystem.com/components/tile/usage/>
[s-charts]: <https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/>
[s-cla]: <https://www.claude.com/blog/improving-frontend-design-through-skills>
[s-data3]: <https://www.datawrapper.de/blog/better-more-responsive-annotations-in-datawrapper-data-visualizations>
[s-dkfake-urgency]: <https://www.deceptive.design/types/fake-urgency/>
[s-dktrick-wording]: <https://www.deceptive.design/types/trick-wording/>
[s-dkvisual-interference]: <https://www.deceptive.design/types/visual-interference/>
[s-govp]: <https://design-system.service.gov.uk/patterns/step-by-step-navigation/>
[s-h1]: <https://www.nngroup.com/articles/photos-as-web-content/>
[s-lin]: <https://linear.app/now/how-we-redesigned-the-linear-ui>
[s-lin3]: <https://linear.app/now/behind-the-latest-design-refresh>
[s-nnbrutalism]: <https://www.nngroup.com/articles/brutalism-antidesign/>
[s-nnc]: <https://www.nngroup.com/articles/confirmation-dialog/>
[s-nncol]: <https://www.nngroup.com/articles/color-enhance-design/>
[s-nncommon]: <https://www.nngroup.com/articles/common-region/>
[s-nncomplex]: <https://www.nngroup.com/articles/complex-application-design/>
[s-nnflat]: <https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/>
[s-nngestalt]: <https://www.nngroup.com/articles/gestalt-proximity/>
[s-nnmobile]: <https://www.nngroup.com/articles/mobile-app-onboarding/>
[s-op2]: <https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_frontend/>
[s-p1]: <https://www.nngroup.com/articles/progress-indicators/>
[s-p2]: <https://www.nngroup.com/articles/skeleton-screens/>
[s-p3]: <https://www.nngroup.com/articles/modal-nonmodal-dialog/>
[s-stripe2]: <https://stripe.com/blog/accessible-color-systems>
[s-tk]: <https://www.nngroup.com/articles/text-over-images/>
[s-ux]: <https://www.nngroup.com/articles/aesthetic-minimalist-design/>
[s-uxt]: <https://www.nngroup.com/articles/visual-hierarchy-ux-definition/>

[f-an23-6]: <https://www.apple.com/newsroom/images/live-action/wwdc-2023/standard/ada/Apple-WWDC23-Design-Awards-Flighty-230605_inline.jpg.large.jpg>
[f-an25-3]: <https://www.apple.com/newsroom/images/2025/06/apple-unveils-winners-and-finalists-of-the-2025-apple-design-awards/article/Apple-WWDC25-Design-Awards-Play_big.jpg.large.jpg>
[f-an25-4]: <https://www.apple.com/newsroom/images/2025/06/apple-unveils-winners-and-finalists-of-the-2025-apple-design-awards/article/Apple-WWDC25-Design-Awards-PBJ-The-Musical_big.jpg.large.jpg>
[f-anhr-12]: <https://www.apple.com/newsroom/images/2024/06/apple-announces-winners-of-the-2024-apple-design-awards/article/Apple-WWDC24-Design-Awards-Rooms-240606_inline.jpg.large.jpg>
[f-anhr-2]: <https://www.apple.com/newsroom/images/2024/06/apple-announces-winners-of-the-2024-apple-design-awards/article/Apple-WWDC24-Design-Awards-Bears-Gratitude-240606_inline.jpg.large.jpg>
[f-anhr-3]: <https://www.apple.com/newsroom/images/2024/06/apple-announces-winners-of-the-2024-apple-design-awards/article/Apple-WWDC24-Design-Awards-New-York-Times-Games-240606_inline.jpg.large.jpg>
[f-anhr-6]: <https://www.apple.com/newsroom/images/2024/06/apple-announces-winners-of-the-2024-apple-design-awards/article/Apple-WWDC24-Design-Awards-Procreate-Dreams-240606_big.jpg.large.jpg>
[f-ans-13]: <https://www.apple.com/newsroom/images/2024/12/apple-honors-2024-app-store-award-winners/article/Apple-App-Store-Awards-2024-DailyArt_inline.jpg.large.jpg>
[f-ans-2]: <https://www.apple.com/newsroom/images/2024/12/apple-honors-2024-app-store-award-winners/article/Apple-App-Store-Awards-2024-Moises_big.jpg.large.jpg>
[f-ans-4]: <https://www.apple.com/newsroom/images/2024/12/apple-honors-2024-app-store-award-winners/article/Apple-App-Store-Awards-2024-Lumy_inline.jpg.large.jpg>
[f-ans-5]: <https://www.apple.com/newsroom/images/2024/12/apple-honors-2024-app-store-award-winners/article/Apple-App-Store-Awards-2024-F1-TV_big.jpg.large.jpg>
[f-ant1-1]: <https://gw.alipayobjects.com/zos/rmsportal/DXDSNzVmrVwVRJCTyaTH.png>
[f-ant1-2]: <https://gw.alipayobjects.com/zos/rmsportal/tMlELOuJrJrrYtTAbnlu.png>
[f-ant1-3]: <https://gw.alipayobjects.com/zos/rmsportal/gniiMTPEHagxaelGBjAe.png>
[f-ant1-4]: <https://gw.alipayobjects.com/zos/rmsportal/mGCufzQKHZvViwxAVPPY.png>
[f-ant3-1]: <https://gw.alipayobjects.com/zos/rmsportal/lVDlIgxvuXSMQvJJVMnu.png>
[f-ant3-2]: <https://gw.alipayobjects.com/zos/rmsportal/DAhkAEIoXYdljmxsJTjl.png>
[f-ant3-3]: <https://gw.alipayobjects.com/zos/rmsportal/OaTkwGfGxRSFsvAlzZMq.png>
[f-ant3-4]: <https://gw.alipayobjects.com/zos/rmsportal/bIJAZcUmaRxJeFxZJwUp.png>
[f-ant3-5]: <https://gw.alipayobjects.com/zos/rmsportal/zUmANVIhBanDnlyOhvaH.png>
[f-ant7-2]: <https://gw.alipayobjects.com/zos/rmsportal/XzKWrNfqIMNnIrwWNJYg.png>
[f-bm1-10]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/77192/original/research-media-file-e5f5859135ea5246f382b86fb1c27d0a.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm1-8]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/77190/original/research-media-file-220d12882ca16c9fa15d67ef69cd8d5f.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm10-11]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/64599/original/research-media-file-51d1bf3c19b8a99fecd83009c3afb15d.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm10-17]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/64605/original/research-media-file-8ece87ba74fd6ecd6d35f963ea46714f.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm10-18]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/64606/original/research-media-file-13a2624347dbbe3f1b0ec6fd4ecbc273.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm10-19]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/64607/original/research-media-file-cfd92a0ab76eb6c229d7601747d68252.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm10-7]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/64595/original/research-media-file-fe1b9f14b57e05aa290bded746caa58f.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm11-11]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/90600/original/research-media-file-4099e34f58d675f82ff92cd45d1a8af3.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm11-8]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/90608/original/research-media-file-513648971dc87e5c32ccd8db4147b12a.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm11-9]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/90598/original/research-media-file-2c32c0027a886743ff906dee9d71d168.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm12-11]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/44459/original/research-media-file-9d94a988fe8671578ad087ec083117c6.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm12-17]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/44465/original/research-media-file-47e2b1c9f1a78993e0493c9a454052ee.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm12-8]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/44447/original/research-media-file-fe182a63c11dbcd4496bd7fc6c8917f6.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm14-11]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/92537/original/research-media-file-07cd6ab38c5a968c898851561fc844f0.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm14-13]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/92539/original/research-media-file-08948dea430249b9c989c867d0ae74d9.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm14-20]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/92546/original/research-media-file-73ed5e59926b157ee8720b2ff2f72c03.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm2-4]: <https://baymard-assets-cdn.imgix.net/blog/avoid-these-ecommerce-graphics-03-toys-r-us-08d0a1ff1a39b5481ae8c3a0c66cb31e.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm3-10]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/150810/original/research-media-file-bebc52be625974906212cf7c6f542fd6.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm3-17]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/150670/original/research-media-file-f713c27e078cf8cb0ddcfb28e6ccd0f2.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm3-3]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/150657/original/research-media-file-422e463e2db2d93e510b981c9c087806.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm3-4]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/150658/original/research-media-file-0fa814e27e7e3140bc49a0a2ddf1264b.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm3-8]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/150662/original/research-media-file-4abaf28c9366bd0b36c2477c26d045fe.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm4-13]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/22445/original/research-media-file-ddd3220e1b5fe229ce4f53ebcea68477.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm4-7]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/22466/original/research-media-file-83b5c689386165e7b4ecbf4d74fc1333.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm4-8]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/22439/original/research-media-file-4c500f3d3fabe7aabb379749fbd545c6.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm5-3]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/28558/original/research-media-file-e20e8d7c446540de611db3882858f2f8.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm5-4]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/28559/original/research-media-file-7eb434a90132e96619604a05438a0bb0.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm5-5]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/28561/original/research-media-file-c4c618a6fee8c854fc5e04fda8bcf28f.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm5-6]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/28562/original/research-media-file-482835a8fe3d290f5b6a7a048d7a5b2c.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm5-7]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/28564/original/research-media-file-c9e6f26900d9756d250a4630d377bea8.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm5-8]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/28566/original/research-media-file-3e8a914ebaf13e8235e06bc0612a8a5f.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm8-14]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/172966/original/research-media-file-65a9809a5c87ff152ec1279657151619.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm8-16]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/172968/original/research-media-file-4f27b8ee07a4b4c5ff914e073c7afb64.jpg?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm8-20]: <https://baymard-assets-cdn.imgix.net/research/media_files/attachments/110510/original/research-media-file-879130625802cf6470daca24db4e6d92.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm9-6]: <https://baymard-assets-cdn.imgix.net/blog/mobile-forms-avoid-inline-labels-03-3817e75fc5ede1c405a75bbadb286c7b.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-bm9-8]: <https://baymard-assets-cdn.imgix.net/blog/mobile-forms-avoid-inline-labels-05-9b8b9bc0edd1a2e0ac7417d25df32b68.png?auto=format&dpr=2&fit=max&q=50&w=880>
[f-c2-16]: <https://cdn.carbondesignsystem.com/cxp-prod-payload-cms/tile-usage-clickable-arrow-do.png>
[f-c2-19]: <https://cdn.carbondesignsystem.com/cxp-prod-payload-cms/tile-usage-clickable-link-dont-1.png>
[f-charts-16]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2022/05/8-line-chart-new-colours.svg>
[f-charts-17]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2022/05/small-multis-square.svg>
[f-charts-18]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2023/05/focus_chart_8_lines_no_tick.svg>
[f-charts-2]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2022/03/Transpose-to-fit-labels.svg>
[f-charts-20]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2022/05/immunisation-chart-before.svg>
[f-charts-21]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2022/05/Immunisation-chart-improved-again.svg>
[f-charts-7]: <https://analysisfunction.civilservice.gov.uk/wp-content/uploads/2022/03/pie-versus-bar-.svg>
[f-cla-1]: <https://assets.claude.com/c15689d28929def7281398d254b1692b67ba34f2.png>
[f-cla-12]: <https://assets.claude.com/35724eea470619dc0db7f196c3b70be31fa6e814.png>
[f-cla-2]: <https://assets.claude.com/899bf3293083a42ded028aa4daa0a4c505ffc561.png>
[f-cla-4]: <https://assets.claude.com/5096e4e90054d8456dce2c8caa8c39e55e912119.png>
[f-cla-5]: <https://assets.claude.com/0b9a125ecab8f3a75aaf877ac838dc371185ed5e.png>
[f-cla-6]: <https://assets.claude.com/9d54f9ef7943105e514ec63f9d609684a895f46d.png>
[f-cla-7]: <https://assets.claude.com/c55b327ad4e7242889786067087a907c5ccf386c.png>
[f-data3-2]: <https://datawrapper.de/cdn-cgi/image/quality=85,width=1600,f=auto,fit=cover/https://kirby.datawrapper.de/media/pages/blog/better-more-responsive-annotations-in-datawrapper-data-visualizations/a46d58c7ff-1740123118/full-201030_annotations3.png>
[f-dkfake-urgency-1]: <https://www.deceptive.design/at-images/deceptive-pattern-types/recwH0yXLQ3VKVN5Y_attdqCxcFrCOTM3z7.webp>
[f-dktrick-wording-1]: <https://www.deceptive.design/at-images/deceptive-pattern-types/rec6PQYS6vAF8s46Y_attSW00RJrUywikvc.webp>
[f-dkvisual-interference-1]: <https://www.deceptive.design/at-images/deceptive-pattern-types/recnXoqp03JicsYDV_attxETjUtsswrVd6D.webp>
[f-govp-10]: <https://design-system.service.gov.uk/patterns/step-by-step-navigation/step-by-step-instructions.png>
[f-govp-8]: <https://design-system.service.gov.uk/patterns/step-by-step-navigation/step-by-step-or.png>
[f-h1-3]: <https://media.nngroup.com/media/editor/alertbox/jazzy-photo-not-seen.jpg>
[f-h1-4]: <https://media.nngroup.com/media/editor/alertbox/thumbnail-viewing.jpg>
[f-h1-5]: <https://media.nngroup.com/media/editor/alertbox/big-closeup-image-viewed-closely.jpg>
[f-lin-17]: <https://webassets.linear.app/images/ornj730p/production/88c9e424655d613e5ccd5e260b7cc1a692d3c068-2352x2808.png?q=95&auto=format&dpr=2>
[f-lin3-3]: <https://webassets.linear.app/images/ornj730p/production/b6d6be14c96978b10553cfb9205be1065087e793-3904x2720.png?q=95&auto=format&dpr=2>
[f-lin3-5]: <https://webassets.linear.app/images/ornj730p/production/51c8d03e31853bae9491d8ac5f05bdf1d7921236-3904x2160.png?q=95&auto=format&dpr=2>
[f-lin3-7]: <https://webassets.linear.app/images/ornj730p/production/67561baa677fbc429d94edd080e95aecabb6bae2-3904x2720.png?q=95&auto=format&dpr=2>
[f-nnbrutalism-3]: <https://media.nngroup.com/media/editor/2017/10/30/craigslist.png>
[f-nnc-6]: <https://media.nngroup.com/media/editor/2018/01/23/mailchimp-type-delete-confirm.png>
[f-nncol-6]: <https://media.nngroup.com/media/editor/2021/05/28/ubereats_color.PNG>
[f-nncommon-10]: <https://media.nngroup.com/media/editor/2020/06/10/commonregionnotnecessaryforgroupings.png>
[f-nncommon-8]: <https://media.nngroup.com/media/editor/2020/06/10/proximityissuesfixedusingcardlayout.png>
[f-nncomplex-7]: <https://media.nngroup.com/media/editor/2020/10/23/6-staged-disclosure.jpeg>
[f-nncomplex-9]: <https://media.nngroup.com/media/editor/2020/10/23/8-reduce-clutter-dashboard-icons.jpeg>
[f-nnflat-10]: <https://media.nngroup.com/media/editor/2017/08/28/abs-abw-blank.png>
[f-nnflat-3]: <https://media.nngroup.com/media/editor/2017/10/27/prs-prw-heat-w.png>
[f-nngestalt-4]: <https://media.nngroup.com/media/editor/2020/07/02/proximity_placementseparatingsearch-wellingtontablet.png>
[f-nngestalt-7]: <https://media.nngroup.com/media/editor/2020/07/02/proximity_addbuttonhiddeninunrelatedgrouping_eddform.png>
[f-nnmobile-11]: <https://media.nngroup.com/media/editor/2020/05/06/noaa.png>
[f-nnmobile-15]: <https://media.nngroup.com/media/editor/2020/05/06/mindnode.png>
[f-nnmobile-8]: <https://media.nngroup.com/media/editor/2020/05/06/anydo.png>
[f-op2-1]: <https://developers.openai.com/cookbook/assets/images/retro_dark.png>
[f-op2-2]: <https://developers.openai.com/cookbook/assets/images/retro_light.png>
[f-p1-4]: <https://s3.amazonaws.com/media.nngroup.com/media/editor/2014/09/11/static-loading-indicator.jpg>
[f-p1-5]: <https://s3.amazonaws.com/media.nngroup.com/media/editor/2014/09/11/do-not-click-twice-warning.jpg>
[f-p2-2]: <https://media.nngroup.com/media/editor/2023/05/18/linkedin_skeletonscreen.jpg>
[f-p3-11]: <https://media.nngroup.com/media/editor/2017/03/23/nonmodal-gmail.png>
[f-p3-3]: <https://media.nngroup.com/media/editor/2017/03/23/modal-gmail.png>
[f-p3-7]: <https://media.nngroup.com/media/editor/2017/03/23/modal-wayfair.png>
[f-stripe2-14]: <https://images.stripeassets.com/fzn2n1nzq965/3ZPP6fI931onmKlwC7w373/c3a945f27ab6743d2fa2ca0563822729/uniform-contrast-values-text.png?w=1078&q=80>
[f-stripe2-15]: <https://images.stripeassets.com/fzn2n1nzq965/6adtkO2ouMiAMZRjBusR2C/5d6f76d0a5f8dac0a908bff95d7e63bc/badges.png?w=1078&q=80>
[f-stripe2-3]: <https://images.stripeassets.com/fzn2n1nzq965/2laRYgsVcz8WlWIhpolle9/962abc3116d0df406b287e9a1e982c2b/original-contrast-comparison.png?w=1078&q=80>
[f-tk-2]: <https://s3.amazonaws.com/media.nngroup.com/media/editor/2015/09/23/spirecom-slide3.png>
[f-tk-3]: <https://s3.amazonaws.com/media.nngroup.com/media/editor/2015/09/23/spirecom-slide3-60_15blackradialoverlay.png>
[f-tk-5]: <https://s3.amazonaws.com/media.nngroup.com/media/editor/2015/09/23/complimentsdk_compliments-making-home-home-2015-09-18-blurred.png>
[f-ux-6]: <https://media.nngroup.com/media/editor/2021/01/15/screenshot-aestheticsofjoycom-20201124-20_28_54.jpg>
[f-uxt-2]: <https://media.nngroup.com/media/editor/2020/12/02/williamssonoma.PNG>
[f-uxt-3]: <https://media.nngroup.com/media/editor/2020/12/02/moma.png>
[f-uxt-4]: <https://media.nngroup.com/media/editor/2020/12/02/nounproject.png>
[f-uxt-6]: <https://media.nngroup.com/media/editor/2020/12/02/hipcamp.png>
[f-uxt-8]: <https://media.nngroup.com/media/editor/2020/12/02/shopify.png>
