# AutoNodes 每日报告

生成时间：2026-12-21 02:50:35

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 84439 |
| 去重后节点数 | 29553 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1726 |
| verified 输出数 | 75 |
| global 输出数 | 300 |
| all 输出数 | 29553 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 32.1 |
| fetch | 5.6 |
| generate | 9.1 |
| geo | 1.4 |
| probe | 70.6 |
| real_test | 160.6 |
| tcp | 57.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 7 | 7 | 0 | 100.0% |
| shadowsocks | 1294 | 1237 | 57 | 95.6% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 520 | 479 | 41 | 92.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 61 |
| speed:ClientOSError | 18 |
| speed:TimeoutError | 14 |
| 204:TimeoutError | 2 |
| geo:TimeoutError | 1 |
| 204:ProxyError | 1 |
| 204:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5452 |
| TimeoutError | 3167 |
| ConnectionRefusedError | 842 |
| OSError | 338 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 770 | 0.927 | 16444 |
| Surfboard-tg-mixed | 1.0 | prefer | 560 | 0.957 | 8359 |
| Au1rxx-base64 | 1.0 | prefer | 491 | 0.965 | 1992 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| ermaozi-get_subscribe | 0.272 | observe | 1 | 1.0 | 433 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3996 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 14156 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4896 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.927 | 714 | 56 | 770 |
| Surfboard-tg-mixed | 0.957 | 536 | 24 | 560 |
| Au1rxx-base64 | 0.965 | 474 | 17 | 491 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 4.7 | 0 |
| SoliSpirit-all | 14156 | yes | 4.2 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 3.9 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.28 | 0 |
| barry-far-vless | 5100 | yes | 2.82 | 0 |
| Surfboard-tg-vless | 4896 | yes | 3.18 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 3.02 | 0 |
| mahdibland-V2RayAggregator | 4582 | yes | 0.49 | 0 |
| MatinGhanbari-all-sub | 3996 | yes | 2.87 | 0 |
| Au1rxx-base64 | 1992 | yes | 0.09 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 61 |
| speed | 32 |
| 204 | 4 |
| geo | 1 |
