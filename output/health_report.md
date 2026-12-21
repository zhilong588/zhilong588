# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-21 06:07:36 |
| 运行耗时 | 369.8s |
| 订阅源总数 | 89 |
| 健康订阅源 | 88 |
| 原始节点 | 84388 |
| 去重后节点 | 29550 |
| TCP 可达 | 3000 |
| 真实可用 | 1293 |
| Verified 输出 | 75 |
| Global 输出 | 300 |
| All 输出 | 29550 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 10.2 |
| geo | 1.7 |
| tcp | 60.7 |
| probe | 108.4 |
| real_test | 131.9 |
| china_check | 41.2 |
| generate | 15.8 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42317 |
| vmess | 23780 |
| shadowsocks | 12403 |
| trojan | 4056 |
| hysteria2 | 1312 |
| http | 208 |
| shadowsocksr | 176 |
| socks | 57 |
| anytls | 32 |
| tuic | 24 |
| hysteria | 23 |

## 评分权重

| 因子 | 权重 |
| --- | --- |
| latency | 20.0 |
| jitter | 15.0 |
| tcp | 10.0 |
| speed | 25.0 |
| fingerprint_resistance | 5.0 |
| protocol_history | 10.0 |
| source_history | 15.0 |

## Top 节点评分

| 评分 | 协议 | 延迟(ms) | 抖动(ms) | 延迟分 | 抖动分 | TCP分 | 协议历史分 | 来源历史分 | 来源 | 服务器 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 98.99 | shadowsocks | 49.3 | 2.4 | 20.0 | 14.91 | 10.0 | 8.96 | 14.62 | mheidari-all | 38.64.138.196 |
| 98.95 | shadowsocks | 49.4 | 3.4 | 20.0 | 14.87 | 10.0 | 8.96 | 14.62 | mheidari-all | 38.64.138.108 |
| 98.82 | vless | 63.7 | 0.5 | 20.0 | 14.98 | 10.0 | 7.23 | 11.61 | Au1rxx-base64 | 68.67.199.250 |
| 98.82 | vless | 64.9 | 0.7 | 20.0 | 14.98 | 10.0 | 7.23 | 11.61 | Au1rxx-base64 | 216.122.186.43 |
| 98.75 | shadowsocks | 50.0 | 4.6 | 20.0 | 14.83 | 10.0 | 8.96 | 14.62 | mheidari-all | 38.64.138.148 |
| 98.73 | shadowsocks | 71.1 | 0.7 | 20.0 | 14.97 | 10.0 | 8.96 | 14.62 | mheidari-all | 15.204.247.244 |
| 98.72 | vless | 13.7 | 3.1 | 20.0 | 14.88 | 10.0 | 7.23 | 11.61 | Au1rxx-base64 | 167.88.61.61 |
| 98.7 | vless | 68.1 | 3.8 | 20.0 | 14.86 | 10.0 | 7.23 | 11.61 | Au1rxx-base64 | 157.254.251.16 |
| 98.6 | shadowsocks | 49.8 | 1.3 | 20.0 | 14.95 | 10.0 | 8.96 | 14.62 | mheidari-all | 38.64.138.119 |
| 98.51 | shadowsocks | 51.1 | 1.3 | 20.0 | 14.95 | 10.0 | 8.96 | 14.62 | mheidari-all | 38.64.138.241 |
| 97.88 | shadowsocks | 72.0 | 12.0 | 20.0 | 14.55 | 9.25 | 8.96 | 14.62 | mheidari-all | 38.128.66.119 |
| 97.82 | shadowsocks | 20.5 | 1.5 | 20.0 | 14.94 | 8.8 | 8.96 | 14.62 | mheidari-all | 69.10.173.62 |
| 97.82 | shadowsocks | 46.4 | 0.2 | 20.0 | 14.99 | 8.75 | 8.96 | 14.62 | mheidari-all | 66.163.114.236 |
| 97.82 | shadowsocks | 85.3 | 0.1 | 20.0 | 15.0 | 8.74 | 8.96 | 14.62 | mheidari-all | 79.127.248.74 |
| 97.8 | shadowsocks | 48.2 | 0.3 | 20.0 | 14.99 | 8.73 | 8.96 | 14.62 | mheidari-all | 38.114.121.53 |
| 97.78 | shadowsocks | 66.1 | 0.5 | 20.0 | 14.98 | 8.72 | 8.96 | 14.62 | mheidari-all | 69.197.129.51 |
| 97.73 | shadowsocks | 61.8 | 0.7 | 20.0 | 14.97 | 8.68 | 8.96 | 14.62 | mheidari-all | 68.67.199.243 |
| 97.72 | shadowsocks | 104.0 | 1.4 | 20.0 | 14.95 | 8.69 | 8.96 | 14.62 | mheidari-all | 78.105.114.18 |
| 97.68 | shadowsocks | 65.5 | 0.8 | 20.0 | 14.97 | 8.63 | 8.96 | 14.62 | mheidari-all | 67.220.95.127 |
| 97.67 | shadowsocks | 62.3 | 2.4 | 20.0 | 14.91 | 8.68 | 8.96 | 14.62 | mheidari-all | 68.67.199.36 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.974 | 76 | 1991 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.953 | 662 | 8359 | prefer |
| mheidari-all | 1.0 | 0.957 | 609 | 16444 | prefer |
| xiaoji235-airport-v2ray-all | 0.438 | 1.0 | 3 | 6732 | observe |
| ermaozi-get_subscribe | 0.272 | 1.0 | 1 | 433 | observe |
| roosterkid-openproxylist-v2ray | 0.261 | 1.0 | 1 | 150 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4849 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1991 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 13977 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4896 | observe |
| barry-far-vless | 0.255 | None | 0 | 5100 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4624 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 58 |
| 204 | all-targets-unavailable | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | True | 75 | 7 | 0.5 |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
