# AutoNodes 每日报告

生成时间：2026-12-21 03:56:15

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 84294 |
| 去重后节点数 | 29553 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1445 |
| verified 输出数 | 75 |
| global 输出数 | 300 |
| all 输出数 | 29553 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 22.9 |
| fetch | 4.9 |
| generate | 9.7 |
| geo | 1.6 |
| probe | 71.4 |
| real_test | 151.7 |
| tcp | 59.4 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 0 | 2 | 0.0% |
| hysteria2 | 12 | 9 | 3 | 75.0% |
| shadowsocks | 1288 | 1155 | 133 | 89.7% |
| vless | 388 | 281 | 107 | 72.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 82 |
| latency-too-low:29.0ms | 5 |
| latency-too-low:29.3ms | 5 |
| latency-too-low:10.4ms | 4 |
| latency-too-low:11.4ms | 4 |
| latency-too-low:28.6ms | 4 |
| latency-too-low:27.9ms | 4 |
| latency-too-low:9.9ms | 3 |
| latency-too-low:11.9ms | 3 |
| latency-too-low:28.1ms | 3 |
| latency-too-low:9.8ms | 3 |
| latency-too-low:12.8ms | 3 |
| latency-too-low:20.6ms | 3 |
| latency-too-low:20.5ms | 3 |
| latency-too-low:21.5ms | 3 |
| latency-too-low:11.7ms | 2 |
| latency-too-low:12.3ms | 2 |
| latency-too-low:10.8ms | 2 |
| latency-too-low:10.6ms | 2 |
| latency-too-low:16.0ms | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4620 |
| TimeoutError | 3308 |
| ConnectionRefusedError | 865 |
| OSError | 235 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 1.0 | prefer | 557 | 0.953 | 8359 |
| mheidari-all | 0.975 | prefer | 643 | 0.896 | 16444 |
| Au1rxx-base64 | 0.774 | prefer | 485 | 0.695 | 1992 |
| xiaoji235-airport-v2ray-all | 0.259 | observe | 3 | 0.333 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3996 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13966 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4896 |
| barry-far-vless | 0.255 | observe | 0 | None | 5100 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| tg-V2RAYProxy | 0.136 | observe | 1 | 0.0 | 0 | 217 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-V2RAYProxy | 0.0 | 0 | 1 | 1 |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| xiaoji235-airport-v2ray-all | 0.333 | 1 | 2 | 3 |
| Au1rxx-base64 | 0.695 | 337 | 148 | 485 |
| mheidari-all | 0.896 | 576 | 67 | 643 |
| Surfboard-tg-mixed | 0.953 | 531 | 26 | 557 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 3.12 | 0 |
| SoliSpirit-all | 13966 | yes | 3.88 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 4.14 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.48 | 0 |
| barry-far-vless | 5100 | yes | 3.27 | 0 |
| Surfboard-tg-vless | 4896 | yes | 3.67 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 3.39 | 0 |
| mahdibland-V2RayAggregator | 4582 | yes | 3.17 | 0 |
| MatinGhanbari-all-sub | 3996 | yes | 3.57 | 0 |
| Au1rxx-base64 | 1992 | yes | 0.94 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| latency-too-low | 161 |
| test_one_timeout | 82 |
| 204 | 2 |
