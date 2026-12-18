# Vultr VPS指南：Vultr价格、机房延迟实测、优缺点和适合谁（附数据）

**Vultr VPS怎么样：按小时计费，33 个机房随开随删，最便宜的每月 $5，适合要灵活开关、给海外访客建站的人；缺点是不退款、关机照样扣费，大陆访问走普通线路，不同运营商、不同时段差得多。** Vultr 是美国的云服务器商，大家说的 Vultr服务器、Vultr云服务器，都是它按小时出租的虚拟服务器。下面的价格来自 Vultr 公开的方案接口，延迟是 2026 年从全国约 290 个电信、联通、移动测试点实测的，早上、晚上各一轮。新账号有最高 $300 试用赠金、30 天内有效，拿不准开哪款，先[用赠金开一台普通型 1 核 2 GB（每月 $10）](https://www.vultr.com/?ref=9644905-9J)试，合适再付费长期用。

**目录**：[**Vultr VPS推荐**](#vultr-vps推荐三款常用方案和价格) · [到大陆的延迟](#vultr服务器到大陆的延迟电信联通移动实测) · [优点](#vultr-vps的优点灵活机房多) · [缺点](#vultr-vps的缺点不退款关机照样扣费) · [适合谁](#vultr怎么样适合谁不适合谁) · [怎么买](#vultr云服务器怎么买注册付款开第一台) · [延迟数据](#延迟数据文件和怎么自己复测) · [常见问题](#常见问题)

## Vultr VPS推荐：三款常用方案和价格

**Vultr VPS推荐先看普通型（Regular）：1 核 1 GB 每月 $5 起，按小时计费，开一台用一个小时花不到 1 美分。** 下面三款在离大陆近的东京、首尔、硅谷、洛杉矶都能开：

> [!TIP]
> **拿不准就选性价比优先的 1 核 2 GB：每月 $10，2 GB 内存装宝塔、跑 WordPress 够用。** 只是练手、测线路，选价格优先的 1 核 1 GB；网站访问多、想要更快的硬盘，选性能优先的高性能 1 核 2 GB。用下面的链接注册，新账号有最高 $300 试用赠金、30 天内有效：三款可以各开一台、换几个机房对比，留下合适的那台，再付费长期用。

<!-- 推荐方案三款表：由 businesses/vultr/github/cards.py 生成，改内容改 cards.json -->
<table>
<thead>
<tr><th width="400" align="center">价格优先</th><th width="400" align="center">⭐ 性价比优先 · 推荐</th><th width="400" align="center">性能优先</th></tr>
</thead>
<tbody>
<tr><td align="center">普通型 1 核 1 GB</td><td align="center"><b>普通型 1 核 2 GB</b></td><td align="center">高性能 1 核 2 GB</td></tr>
<tr><td align="center">$5&nbsp;/&nbsp;月</td><td align="center"><b>$10&nbsp;/&nbsp;月</b></td><td align="center">$12&nbsp;/&nbsp;月</td></tr>
<tr><td align="center">1 GB 内存 · 25 GB SSD</td><td align="center"><b>2 GB 内存 · 55 GB SSD</b></td><td align="center">2 GB 内存 · 50 GB NVMe</td></tr>
<tr><td align="center">每月 1 TB 流量</td><td align="center"><b>每月 2 TB 流量</b></td><td align="center">每月 3 TB 流量</td></tr>
<tr><td align="center">练手、测线路够用</td><td align="center"><b>装宝塔、WordPress 够用</b></td><td align="center">AMD 处理器，硬盘更快</td></tr>
<tr><td align="center"><a href="https://www.vultr.com/?ref=9644905-9J">领 $300 赠金开通</a></td><td align="center"><b><a href="https://www.vultr.com/?ref=9644905-9J">👉 领 $300 赠金开通</a></b></td><td align="center"><a href="https://www.vultr.com/?ref=9644905-9J">领 $300 赠金开通</a></td></tr>
</tbody>
</table>

价格以 Vultr 购买页为准；同一款开在圣保罗要贵 50%。赠金要绑定信用卡或 PayPal 才到账，开机按正常价格从赠金里扣；30 天后没用完的作废，还开着的服务器从那时起按小时收费，不打算留的到期前删掉。

几个容易看错的地方：

- **“每月 $5”是封顶价。** Vultr 按小时计费，一个月最多算 672 小时；开了半个月就删，只付半个月左右的钱。
- **流量是整个账号共用的。** 账号每月先送 2 TB 出站流量，每台服务器的额度再加进去，所有服务器一起用；用超了每 GB 收 $0.01。
- **更大的配置随时能升级。** 在控制台里改方案就行，只能往上升，不能降回小的。

## Vultr服务器到大陆的延迟：电信、联通、移动实测

**Vultr服务器到大陆没有一个三家都快的机房：电信开硅谷，移动开首尔，联通多数时段东京最快，但同一家不同时段能差一百多毫秒，开机房前先测一次。** 下面是全国约 290 个电信、联通、移动测试点 ping Vultr 官方测速地址的平均延迟，一共测了三轮：12 月清晨、12 月上午、11 月晚上。全部 33 个机房的数据就在这个仓库的 `data/` 文件夹里，三家运营商分开列，文件说明和复测办法见[延迟数据文件和怎么自己复测](#延迟数据文件和怎么自己复测)。

<img src="images/latency-by-carrier.svg" alt="Vultr 离大陆近的 7 个机房到电信、联通、移动的平均延迟" width="100%">

*图：12 月早上那一轮，每个机房里最快的那家运营商数字加粗。*

<table>
<thead>
<tr><th width="226" align="center">机房</th><th width="263" align="center">电信（早 / 晚）</th><th width="263" align="center">联通（早 / 晚）</th><th width="263" align="center">移动（早 / 晚）</th></tr>
</thead>
<tbody>
<tr><td align="center">东京</td><td align="center">181 / 205 ms</td><td align="center">257 / 121 ms</td><td align="center">158 / 167 ms</td></tr>
<tr><td align="center">大阪</td><td align="center">229 / 227 ms</td><td align="center">214 / 229 ms</td><td align="center">190 / 206 ms</td></tr>
<tr><td align="center">首尔</td><td align="center">196 / 223 ms</td><td align="center">396 / 237 ms</td><td align="center">164 / 166 ms</td></tr>
<tr><td align="center">新加坡</td><td align="center">350 / 368 ms</td><td align="center">200 / 249 ms</td><td align="center">169 / 277 ms</td></tr>
<tr><td align="center">洛杉矶</td><td align="center">192 / 202 ms</td><td align="center">254 / 294 ms</td><td align="center">199 / 200 ms</td></tr>
<tr><td align="center">硅谷</td><td align="center">174 / 179 ms</td><td align="center">190 / 213 ms</td><td align="center">200 / 196 ms</td></tr>
<tr><td align="center">西雅图</td><td align="center">210 / 211 ms</td><td align="center">266 / 300 ms</td><td align="center">194 / 195 ms</td></tr>
</tbody>
</table>

表里“早”是 12 月清晨 6 点前后，“晚”是 11 月晚上 9 点前后，不是同一天，只看大概的差别。12 月上午 9～11 点又测了一轮全部 33 个机房：联通到东京 130 毫秒，移动到东京 259、到首尔 210 毫秒，数据在 `data/2026-12-forenoon.csv`。

- **电信选硅谷。** 早上 174、晚上 179 毫秒，两轮都是电信最快的机房；洛杉矶差一点。
- **移动选首尔。** 三轮在 164～210 毫秒；东京清晨和晚上约 160，上午一轮到了 259。
- **联通多数时段东京最快。** 晚上 121、上午 130 毫秒；清晨那一轮却要 257 毫秒，到首尔要 396 毫秒。联通用户开日韩机房前，在自己常用的时段先测一次。
- **同一家运营商，省份不同也差很多。** 早上移动到东京，江苏、浙江、重庆的测试点在 66～85 毫秒，新疆、辽宁、云南在 180～230 毫秒。

测自己的宽带到各机房，用 vultr-vps-speedtest 仓库里的脚本，一条命令测完 33 个机房。

## Vultr VPS的优点：灵活、机房多

**Vultr 最大的好处是灵活：按小时计费，33 个机房随时开、随时删，换机房、换 IP 都只是新开一台的事。**

- **按小时计费，最少算 1 小时。** 想测一条线路、跑一个临时任务，开几个小时再删掉，几美分就够。
- **机房多，覆盖六个大洲。** 亚洲有东京、大阪、首尔、新加坡、孟买、班加罗尔、德里、特拉维夫，北美 11 个，欧洲 9 个，南美、大洋洲各 2 个，非洲 1 个。给海外访客建站，能开在离访客最近的地方。
- **付款方式多。** 信用卡、PayPal、支付宝都能付；微信支付不行。
- **后台工具齐全。** 快照、自动备份、防火墙、私有网络、对象存储都在控制台里，开发者还能用 API 开机、删机。
- **配置一路能往上加。** 从每月 $5 的普通型，到高频型、高性能型、独享 CPU 的优化型，再到 GPU 服务器，都在同一个账号里开。

## Vultr VPS的缺点：不退款、关机照样扣费

**Vultr 的缺点集中在钱和线路上：不退款，关机照样扣费，没有香港机房，到大陆走的是普通线路。**

<img src="images/stop-vs-destroy.svg" alt="Vultr 计费：关机照样扣费，删除才停止计费" width="100%">

*图：开机、关机都在计费，删除（Destroy）以后才停；快照和保留 IP 另外计费。*

- **不退款。** Vultr 官方常见问题写明不提供退款，充进去的钱只能用掉。按需要的金额充，别一次充太多；扣错钱这类账单问题开工单找客服，详细做法见 [Vultr 退款和停止扣费](https://www.vultr-cn.com/tuikuan/?f=gh-vps)。
- **关机照样扣费。** 关机（Stop）以后 CPU、内存、硬盘和 IP 还给你留着，照常计费；删除（Destroy）才停止计费，数据也一起清掉。要留数据先做快照，快照另外按容量计费，每 GB 每月 $0.05。保留 IP（Reserved IP）是每小时 $0.004，约每月 $3，不用也要删。
- **没有香港和台湾机房。** 离大陆最近的是东京、大阪、首尔，延迟比香港机房高一截。
- **到大陆是普通线路。** 不是 CN2 GIA 这类给大陆优化过的线路，同一个机房早晚能差一倍；上一节晚上那一轮，各机房有 3%～29% 的测试点超时，早上那一轮 7 个机房里只有电信到东京、首尔有一成左右超时。
- **久不用会被要求重新验证。** 账号很久没开机，再开时可能提示 “Due to account inactivity, please verify your payment details”，要重新验证付款方式才能开。

## Vultr怎么样：适合谁、不适合谁

**Vultr 适合要灵活开关、按小时付钱、机房选择多的人；网站主要给大陆访客看、又要晚高峰稳定的，不适合。**

<table>
<thead>
<tr><th width="508" align="left">适合</th><th width="508" align="left">不适合</th></tr>
</thead>
<tbody>
<tr><td align="left">测线路、做实验，用几个小时就删</td><td align="left">网站主要给大陆访客看，晚高峰也要稳：选 CN2 GIA 线路的 VPS，或者备案后用国内云</td></tr>
<tr><td align="left">给海外访客建站，访客在欧美、东南亚、日韩</td><td align="left">想买了不合适再退款：Vultr 不退款</td></tr>
<tr><td align="left">要好几个国家的机房和 IP，随时换</td><td align="left">只要一台长期跑、不在乎灵活：年付的便宜 VPS 更省</td></tr>
<tr><td align="left">开发者，用 API 自动开机、删机</td><td align="left">只有微信支付：Vultr 不收微信</td></tr>
</tbody>
</table>

拿不准的，用新账号的 $300 赠金开一台，跑一个晚上，看看晚高峰的延迟和下载速度，再决定长期用不用。

## Vultr云服务器怎么买：注册、付款、开第一台

**买 Vultr云服务器分三步：注册并绑定付款方式，充值，选机房和方案开机。** 后台是英文的，按下面的顺序点就行：

1. **注册。** 填邮箱和密码，到邮箱里点验证链接。
2. **绑定付款方式、充值。** 在 Billing 里选信用卡、PayPal 或支付宝；用支付宝的，先充值再开机。
3. **开机。** 点 Deploy 新建服务器，选 Cloud Compute，再依次选机房（大陆访问按上面的延迟选）、系统（Debian、Ubuntu 都行）、方案，最后点 Deploy Now。几分钟后在服务器详情页能看到 IP 和 root 密码。
4. **用完删除。** 不用了在服务器详情页点 Destroy，才会停止计费。

开好以后先测一次自己那台服务器到你家的延迟：同一个机房里，不同 IP 走的线路也可能不一样，慢的话在同一个机房新开一台换个 IP，留下快的那台。

## 延迟数据文件和怎么自己复测

**这个仓库的 `data/` 里是三轮实测的原始汇总：全国约 290 个电信、联通、移动测试点 ping Vultr 官方测速地址，三家运营商分开算，可以直接拿去用。**

<table>
<thead>
<tr><th width="330" align="left">文件</th><th width="380" align="left">测了什么</th><th width="306" align="left">时间（北京时间）</th></tr>
</thead>
<tbody>
<tr><td align="left"><code>data/2026-12-morning.csv</code></td><td align="left">全部 33 个机房，每家运营商约 93～100 个测试点</td><td align="left">2026 年 12 月，清晨 6 点到 6 点半</td></tr>
<tr><td align="left"><code>data/2026-12-forenoon.csv</code></td><td align="left">全部 33 个机房，每家运营商约 91～97 个测试点</td><td align="left">2026 年 12 月，上午 9 点到 11 点</td></tr>
<tr><td align="left"><code>data/2026-11-evening-7regions.csv</code></td><td align="left">离大陆近的 7 个机房，每家约 90 个测试点</td><td align="left">2026 年 11 月，晚上 9 点前后</td></tr>
</tbody>
</table>

每一行是“一个机房 × 一家运营商”。各列：地区、机房、测速域名、运营商、测试点数、有回应的测试点、超时率%、平均延迟（毫秒）；12 月两份另有中位数和 25、75 分位。超时的测试点没算进平均值。`python3 summarize.py` 列出每一轮里三家运营商各自最快的 5 个机房；`python3 summarize.py 东京 首尔` 只看这几个机房。

自己复测分三步：

1. 打开 ITDOG（itdog.cn）的“在线 Ping”，测试点只勾“中国电信”“中国联通”“中国移动”，去掉“港澳台、海外”。
2. 输入一个 Vultr 测速域名（例如 `hnd-jp-ping.vultr.com`，每个机房的域名在 CSV 的“测速域名”一列），点“单次测试”，等全部测试点出结果。
3. 按运营商把有回应的测试点延迟取平均，超时的单独数。晚上 8 点到 11 点再测一遍，和白天的比。

每个测试点只 ping 一次，看的是几十个测试点的平均。数据按 CC BY 4.0 授权，转载注明出处即可，见 `LICENSE`。

## 常见问题

### Vultr VPS怎么样，新手能用吗？

**能用。** 后台是英文的，但开机只要选机房、系统、方案三样；按小时计费，开错了删掉重开只损失几美分。注意两件事：关机照样扣费，钱充进去不退。

### Vultr服务器能退款吗？

**不能。** Vultr 官方写明不提供退款。按需要的金额充值，用不到的服务器及时删除。

### Vultr 有香港机房吗？

**没有，台湾也没有。** 离大陆最近的是东京、大阪、首尔；移动先看首尔，电信先看硅谷，联通先看东京，在自己常用的时段测过再定。

### 关机了为什么还在扣费？

**关机（Stop）不停止计费，删除（Destroy）才停。** 关机后硬盘、IP 还给你保留着，所以照常收费。不想丢数据，先做快照再删除。

### Vultr 能用支付宝吗？

**能，微信支付不行。** 支付宝要先充值再用；信用卡、PayPal 也都能付。

### 新用户 $300 赠金是什么？

**新注册的账号最高能拿 $300 试用赠金，30 天内有效。** 要绑定信用卡或 PayPal 才到账，开机按正常价格从赠金里扣，用来试各个机房、各个方案；30 天后没用完的作废，还开着的服务器开始按小时收费。注册入口就是[开头方案表](#vultr-vps推荐三款常用方案和价格)里的“领 $300 赠金开通”。

[回到 Vultr VPS推荐](#vultr-vps推荐三款常用方案和价格)
