# Vultr VPS各机房到中国大陆的实测延迟数据

**Vultr VPS 到中国大陆没有一个三家运营商都快的机房：电信到硅谷最快，移动到首尔最稳，联通多数时段到东京最快，但同一家运营商不同时段能差一百多毫秒。** 这个仓库放的是全国约 290 个电信、联通、移动测试点 ping Vultr 官方测速地址的结果，三家运营商分开算，写明哪天、几点、怎么测的，可以拿去直接用，也可以照下面的办法自己复测。

## 数据文件

| 文件 | 测了什么 | 时间（北京时间） |
| --- | --- | --- |
| `data/2026-12-morning.csv` | 全部 33 个机房，每家运营商约 93～100 个测试点 | 2026 年 12 月，清晨 6 点到 6 点半 |
| `data/2026-12-forenoon.csv` | 全部 33 个机房，每家运营商约 91～97 个测试点 | 2026 年 12 月，上午 9 点到 11 点 |
| `data/2026-11-evening-7regions.csv` | 离大陆近的 7 个机房，每家约 90 个测试点 | 2026 年 11 月，晚上 9 点前后 |

每一行是“一个机房 × 一家运营商”。各列：地区、机房、测速域名、运营商、测试点数、有回应的测试点、超时率%、平均延迟（毫秒）；12 月两份另有中位数和 25、75 分位。超时的测试点没算进平均值。

## 离大陆近的 7 个机房（平均延迟，毫秒）

<table>
<thead>
<tr><th align="center">机房</th><th align="center">电信 早上</th><th align="center">电信 晚上</th><th align="center">联通 早上</th><th align="center">联通 晚上</th><th align="center">移动 早上</th><th align="center">移动 晚上</th></tr>
</thead>
<tbody>
<tr><td align="center">东京</td><td align="center">181</td><td align="center">205</td><td align="center">257</td><td align="center">121</td><td align="center">158</td><td align="center">167</td></tr>
<tr><td align="center">大阪</td><td align="center">229</td><td align="center">227</td><td align="center">214</td><td align="center">229</td><td align="center">190</td><td align="center">206</td></tr>
<tr><td align="center">首尔</td><td align="center">196</td><td align="center">223</td><td align="center">396</td><td align="center">237</td><td align="center">164</td><td align="center">166</td></tr>
<tr><td align="center">新加坡</td><td align="center">350</td><td align="center">368</td><td align="center">200</td><td align="center">249</td><td align="center">169</td><td align="center">277</td></tr>
<tr><td align="center">洛杉矶</td><td align="center">192</td><td align="center">202</td><td align="center">254</td><td align="center">294</td><td align="center">199</td><td align="center">200</td></tr>
<tr><td align="center">硅谷</td><td align="center">174</td><td align="center">179</td><td align="center">190</td><td align="center">213</td><td align="center">200</td><td align="center">196</td></tr>
<tr><td align="center">西雅图</td><td align="center">210</td><td align="center">211</td><td align="center">266</td><td align="center">300</td><td align="center">194</td><td align="center">195</td></tr>
</tbody>
</table>

早上是 2026 年 12 月清晨 6 点前后，晚上是 2026 年 11 月 9 点前后，不是同一天，只能看大概的差别；12 月上午那一轮见 `data/2026-12-forenoon.csv`。

## 从数据里看到的

- **电信最稳的是硅谷**：早上 174、晚上 179 毫秒，两次都是电信最快的机房。
- **移动到首尔最稳**：三轮在 164～210 毫秒；到东京清晨和晚上约 160 毫秒，上午那一轮到了 259。
- **联通时段差别最大**：晚上到东京 121、上午 130 毫秒；清晨那一轮却要 257 毫秒，到首尔更是 396 毫秒。联通用户开日韩机房，在自己常用的时段先测一次。
- **同一家运营商，不同省份差很多**：早上移动到东京，江苏、浙江、重庆的测试点只要 66～85 毫秒，新疆、辽宁、云南要 180～230 毫秒。
- **远的机房**：早上联通到德里 140、法兰克福 158 毫秒，反而比到东京快；南美、约翰内斯堡三家都在 300 毫秒以上。全部 33 个机房见 `data/2026-12-morning.csv`。

## 怎么自己复测

1. 打开 ITDOG（itdog.cn）的“在线 Ping”，测试点只勾“中国电信”“中国联通”“中国移动”，去掉“港澳台、海外”。
2. 输入一个 Vultr 测速域名（例如 `hnd-jp-ping.vultr.com`，完整清单在 vultr-vps-speedtest 仓库里），点“单次测试”，等全部测试点出结果。
3. 按运营商把有回应的测试点延迟取平均，超时的单独数。晚上 8 点到 11 点再测一遍，和白天的比。
4. 想测自己的宽带到各机房，用 vultr-vps-speedtest 仓库里的脚本，一条命令测完 33 个机房。

`python3 summarize.py` 会列出每一轮测试里三家运营商各自最快的 5 个机房；`python3 summarize.py 东京 首尔` 只看这几个机房。

## 说明

- 每个测试点只 ping 一次，单次结果会有波动，看的是几十个测试点的平均。测试点大多是家庭宽带。
- 超时多半是测试点那边的网络挡了 ping，不一定是机房的问题。
- 测速域名是 Vultr 公开的，和买到的服务器在同一个机房，但不一定是同一段 IP、同一条线路。
- 数据按 CC BY 4.0 授权，转载注明出处即可，见 `LICENSE`。
