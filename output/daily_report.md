# AutoNodes 每日报告

生成时间：2026-12-21 09:18:25

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 90/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/87 |
| 原始节点数 | 97908 |
| 去重后节点数 | 29929 |
| TCP 可达数 | 3000 |
| 真测通过数 | 751 |
| verified 输出数 | 3 |
| global 输出数 | 300 |
| all 输出数 | 29929 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 17.6 |
| fetch | 11.5 |
| generate | 16.1 |
| geo | 1.5 |
| probe | 109.4 |
| real_test | 78.7 |
| tcp | 59.5 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| hysteria2 | 14 | 14 | 0 | 100.0% |
| shadowsocks | 166 | 159 | 7 | 95.8% |
| vless | 623 | 578 | 45 | 92.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 50 |
| 204:all-targets-unavailable | 3 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4453 |
| TimeoutError | 3369 |
| ConnectionRefusedError | 885 |
| OSError | 244 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 258 | 0.984 | 1992 |
| Surfboard-tg-mixed | 1.0 | prefer | 186 | 0.957 | 8302 |
| mheidari-all | 0.965 | prefer | 356 | 0.888 | 17165 |
| 0xRadikal-all | 0.335 | observe | 1 | 1.0 | 12723 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 14097 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 9 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 9 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.888 | 316 | 40 | 356 |
| Surfboard-tg-mixed | 0.957 | 178 | 8 | 186 |
| Au1rxx-base64 | 0.984 | 254 | 4 | 258 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| 0xRadikal-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17165 | yes | 7.22 | 0 |
| SoliSpirit-all | 14097 | yes | 6.6 | 0 |
| 0xRadikal-all | 12723 | yes | 1.06 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 6.14 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.08 | 0 |
| barry-far-vless | 5102 | yes | 4.46 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 4.71 | 0 |
| Surfboard-tg-vless | 4814 | yes | 5.88 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 4.22 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 4.92 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 1619 to 751 |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 50 |
| 204 | 3 |
