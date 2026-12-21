# AutoNodes 每日报告

生成时间：2026-12-21 06:08:09

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 84388 |
| 去重后节点数 | 29550 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1293 |
| verified 输出数 | 75 |
| global 输出数 | 300 |
| all 输出数 | 29550 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 41.2 |
| fetch | 10.2 |
| generate | 15.8 |
| geo | 1.7 |
| probe | 108.4 |
| real_test | 131.9 |
| tcp | 60.7 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 12 | 12 | 0 | 100.0% |
| shadowsocks | 1045 | 997 | 48 | 95.4% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 292 | 281 | 11 | 96.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 58 |
| 204:all-targets-unavailable | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4401 |
| TimeoutError | 3335 |
| ConnectionRefusedError | 865 |
| OSError | 192 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 1.0 | prefer | 662 | 0.953 | 8359 |
| mheidari-all | 1.0 | prefer | 609 | 0.957 | 16444 |
| Au1rxx-base64 | 1.0 | prefer | 76 | 0.974 | 1991 |
| xiaoji235-airport-v2ray-all | 0.438 | observe | 3 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.272 | observe | 1 | 1.0 | 433 |
| roosterkid-openproxylist-v2ray | 0.261 | observe | 1 | 1.0 | 150 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1991 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13977 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 4 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 4 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.953 | 631 | 31 | 662 |
| mheidari-all | 0.957 | 583 | 26 | 609 |
| Au1rxx-base64 | 0.974 | 74 | 2 | 76 |
| roosterkid-openproxylist-v2ray | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 3 | 0 | 3 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 7.56 | 0 |
| SoliSpirit-all | 13977 | yes | 5.54 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 6.93 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.86 | 0 |
| barry-far-vless | 5100 | yes | 4.82 | 0 |
| Surfboard-tg-vless | 4896 | yes | 5.84 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 5.07 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 1.89 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 5.62 | 0 |
| Au1rxx-base64 | 1991 | yes | 1.95 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 58 |
| 204 | 1 |
