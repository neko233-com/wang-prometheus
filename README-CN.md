# wang-prometheus

[English](README.md) | 简体中文 | [自动生成双语 API](docs/API.html)

Prometheus 文本格式 0.0.4 指标注册表，支持计数器、Gauge、累积分桶直方图。指标标签排序并转义，每个指标族具有一致元数据；参考[官方文本格式](https://prometheus.io/docs/instrumenting/exposition_formats/)。

## 约定

- `CounterAdd`、`CounterInc`、`GaugeSet`、`HistogramObserve` 返回布尔值；false 表示拒绝且不修改数据。旧调用忽略返回值仍可以直接调用。
- 注册标签会保存独立副本，标签身份按排序且带引号的转义文本判断，不再按分隔符拼接。仅接受经典兼容 ASCII 指标名与标签名，`__` 保留，直方图 `le` 由库生成。控制字符仅允许 LF、TAB；HELP 及标签转义反斜线、换行，标签还转义引号。
- 同指标族的类型、HELP 一致。直方图边界必须有限、严格递增且同指标族一致；生成的 `_bucket`、`_sum`、`_count` 禁止与其他指标族冲突。计数器增量必须有限且非负；溢出拒绝。直方图观测及累积总和须有限，计数溢出拒绝。Gauge 非有限值使用 `NaN`、`+Inf`、`-Inf`。
- 单所有者可变注册表，请勿直接修改公开字段或跨线程无同步使用。本库不限制基数及输出内存，不提供外部 Prometheus 服务、TLS、remote write 或 OpenMetrics 1.0；`HandleScrape` 仅构建响应。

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
