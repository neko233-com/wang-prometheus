# wang-prometheus

[English](README.md) | 简体中文 | [自动生成双语 API](docs/API.html)

Prometheus 文本格式 0.0.4 指标注册表，支持计数器、Gauge、累积分桶直方图。指标标签排序并转义，每个指标族具有一致元数据；参考[官方文本格式](https://prometheus.io/docs/instrumenting/exposition_formats/)。

## 约定

- `CounterAdd`、`CounterInc`、`GaugeSet`、`HistogramObserve` 返回布尔值；false 表示拒绝且不修改数据。旧调用忽略返回值仍可以直接调用。
- 注册标签会保存独立副本，标签身份按排序且带引号的转义文本判断，不再按分隔符拼接。仅接受经典兼容 ASCII 指标名与标签名，`__` 保留，直方图 `le` 由库生成。控制字符仅允许 LF、TAB；HELP 及标签转义反斜线、换行，标签还转义引号。
- 同指标族的类型、HELP 一致。直方图边界必须有限、严格递增且同指标族一致；生成的 `_bucket`、`_sum`、`_count` 禁止与其他指标族冲突。计数器增量必须有限且非负；溢出拒绝。直方图观测及累积总和须有限，计数溢出拒绝。Gauge 非有限值使用 `NaN`、`+Inf`、`-Inf`。
- 单所有者可变注册表，使用仅操作接口，禁止跨线程无同步使用。默认和可配置基数/字节预算见下文。不提供外部 Prometheus 服务、TLS、remote write 或 OpenMetrics 1.0；`HandleScrape` 仅构建响应。

## 验证及生成文档

```sh
wang test tests/Prometheus.test.wang --strict -j 1
wang test tests/Prometheus.test.wang --strict --native -j 1
wang run tests/smoke.wang
wang run tools/GenerateApi.wang
```

Wang 1.0.9 macOS arm64 实测 VM 11/11、Native 11/11，7 个公开函数的 API 从双语源码注释自动生成 HTML，重复生成一致。


2026-12-29：旧声明迁移到 `const`；当前 Mac arm64 编译器严格 VM/native 各 11/11。

严格所有权修正：注册表及序列自身修改样本；已有直方图无需分配替代序列，渲染排序使用整数索引而非借用对象。严格包及调用者检查通过，VM/Native 各 11 项。未部署真实采集服务。

## 有界指标注册表和输出

默认 NewRegistry 限 256 指标族、4096 唯一序列、4MiB 逻辑元数据、8MiB UTF-8 输出；NewBoundedRegistry 支持调用者选择正数上限（最大 4096 指标族、16384 序列、元数据/输出各 16MiB）。非法配置 Ok=false 并关闭注册表。名称 ASCII 128 字节，HELP UTF-8 1024 字节，最多 16 标签（键 128 ASCII 字节、值 256 UTF-8 字节），64 有限 histogram buckets。不要把用户 ID、会话 ID 或无限路径参数当标签。

FamilyCount、SeriesCount、MetadataBytes 查询接纳状态。后者是逻辑保留字节预算（名称/HELP、原始与缓存转义标签、索引键、bucket/count、指标族及固定条目开销），不是实际堆/RSS。拒绝新增不修改状态；已经接纳的序列达到上限仍可更新且不增加元数据。指标族和精确序列索引、稳定缓存键归并排序；未声明吞吐、分配或并发性能。

推荐 RenderBounded 的 Ok/Error/Text，按行校验精确输出，超限返回空 Text 与 scrape_output_limit，绝无部分指标。兼容 Render 在拒绝时也返回空字符串，不代表成功。HandleScrape 拒绝输出时固定 503（HEAD 仅响应头），输入上限 16KiB，校验 HTTP/1.0 或 1.1 请求行，不是完整 HTTP 解析器/服务。Registry 改为仅操作的名义接口，旧直接 Items/原始对象构造不支持；静态检查调用者不能访问内表，不是任意反射/unsafe 沙箱。

冻结 Wang 1.0.10 Mac arm64 精确编译器 SHA256 35f2e625b11b2976bb646ea1b2ea1d656bec898b7ce970b9dbd0c335d49573df：包/调用者严格所有权，受影响 VM/native 各 15/15，外部访问字段/修改限制/隐式类型/转换 4 个拒绝及 1 正常调用者。使用 WANG_GATE_COMPILER=wang python3 -B integration/CheckOpaqueRegistry.py 复验；无真实 Prometheus/外部服务/TLS/跨平台/吞吐量验收。

Canonical source uses `Prometheus` code-visible dependency/import alias, exact `src/Lib.wang` entry and unchanged Git distribution identity. Actual CWANG=0 Mac strict retirement19f2689: ownership clean and 15/15 existing synthetic VM tests. No new live endpoint/native/platform/production claim.
