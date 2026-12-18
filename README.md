# IRIS 意大利光储项目评审工作流

这套中文 Codex Skill 用于从飞书评审表核对项目参数，在 IRIS 中建立草稿、导出测算资料，并比较纯光、绿储和灰储的 30 年收入。

## 下载与安装

1. [下载 ZIP](https://github.com/Linzhangcmingdan/iris-report-workflow.italy/archive/refs/heads/main.zip) 并解压。只复制里面的 `iris-italy-review` 文件夹，保留子目录。
2. 仅供当前项目使用时，放到项目下的 `.agents/skills/`。个人所有项目使用时，Windows 放到 `%USERPROFILE%\.agents\skills\`，macOS 或 Linux 放到 `~/.agents/skills/`。目标目录不存在时先创建。如已有同名技能，先备份。
3. 确认目录结构为 `.agents/skills/iris-italy-review/SKILL.md`。在 Codex 中重新打开项目，开启新对话，输入下方示例。若技能未加载，重启 Codex 后再试。

首次使用可先做只读检查。

> $iris-italy-review 请说明核对三方案需要哪些输入，以及怎么区分运营年和项目年。先不要操作平台。

## 常用任务

| 目标 | 给 Codex 的示例指令 |
| --- | --- |
| 核对飞书 | $iris-italy-review 读取我提供的评审表，对照 IRIS 的装机、送出、P90、支架、电价区和投运月份。列出差异，不修改数据。 |
| 建立草稿 | $iris-italy-review 根据我指定的项目列查重，新建纯光草稿并回读，缺失字段列为待核项，暂不启动测算。 |
| 导出资料 | $iris-italy-review 按站名、版本和税后 IRR 匹配三个方案，下载 PDF、首年及换电年 15 分钟明细、运营年现金流。 |
| 复核原报告 | $iris-italy-review 按原报告逐年对账，给我三色 Excel 和保留 10 位小数的制表符 TXT。 |
| 统一零价情景 | $iris-italy-review 三方案使用同一电价区和同一组零价时段，新增零价集中在光伏高出力时段。计算含弃光电价，列出与原报告的差异。 |
| 储能单独回报 | $iris-italy-review 按同日期税后项目现金流分别计算绿储减纯光、灰储减纯光的增量 XIRR，解释投资和换电时点。 |

## 开始前准备

- 提供项目编号、站名、容量、测算日期、方案版本、电价区和需要的交付格式。电价区支持 NORD、CNOR、CSUD、SUD、CALA、SICI、SARD。
- 在线操作需要可用的浏览器或连接器，以及使用者自己的飞书和 IRIS 权限。需要时自行登录。只做离线测算可直接提供本地文件。
- 复核收入需要运营年现金流和 15 分钟明细。延期投运时补充储能首次投运年，换电时补充换电年。情景重算另需对应区域的长期均价、零价小时，按需提供含弃光捕获价预测。
- 生成草稿、启动测算、复制分享码和回填飞书分别按授权执行。请勿将实际评审表、项目文件、分享码、凭据或内部链接上传到公开仓库或 Issue。

## 两种收入口径

**复核原报告**保留 IRIS 年度收入和电量，在需要时校准分项价格。**独立情景**按新假设重算，单列与原报告的差额。固定年度充放电量的估算不能替代逐时调度优化。

光伏含弃光捕获价按直售收入除以直售量与弃光量之和计算。系统含弃光综合价还计入储能放电及购电成本。完整口径见[测算与交付指南](iris-italy-review/references/analysis.md)。

## 本地对账示例

仓库提供操作说明和一个 Python 3 年度对账脚本。平台操作和报表生成由 Codex 根据技能执行。脚本仅使用标准库，输入为按指南整理后的单方案 CSV。示例为虚构数据，可在仓库根目录运行。

```sh
python iris-italy-review/scripts/check_years.py examples/annual.csv --years 2
```

预期两年的直售量分别为 5 和 8 MWh，最后两列差额均为零。实际 30 年数据省略 `--years 2`。年份不连续、参数缺失或对账差额超过 0.01 欧元时，脚本以非零状态退出。

## 文件导航

- [技能入口](iris-italy-review/SKILL.md)
- [飞书与 IRIS 操作指南](iris-italy-review/references/platforms.md)
- [收益测算、零价与现金流口径](iris-italy-review/references/analysis.md)
- [年度对账脚本](iris-italy-review/scripts/check_years.py) 和 [模拟输入](examples/annual.csv)
