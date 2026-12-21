# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-21 09:17:50 |
| 运行耗时 | 294.4s |
| 订阅源总数 | 91 |
| 健康订阅源 | 90 |
| 原始节点 | 97908 |
| 去重后节点 | 29929 |
| TCP 可达 | 3000 |
| 真实可用 | 751 |
| Verified 输出 | 3 |
| Global 输出 | 300 |
| All 输出 | 29929 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 11.5 |
| geo | 1.5 |
| tcp | 59.5 |
| probe | 109.4 |
| real_test | 78.7 |
| china_check | 17.6 |
| write_verified | 0.0 |
| generate | 16.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46534 |
| vmess | 31265 |
| shadowsocks | 13861 |
| trojan | 4254 |
| hysteria2 | 1464 |
| http | 208 |
| shadowsocksr | 176 |
| socks | 54 |
| anytls | 34 |
| hysteria | 31 |
| tuic | 27 |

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
| 100.0 | vless | 4.1 | 0.5 | 20.0 | 14.98 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 38.86.135.90 |
| 100.0 | vless | 4.9 | 1.4 | 20.0 | 14.95 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 142.202.49.105 |
| 100.0 | vless | 5.2 | 2.2 | 20.0 | 14.92 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 5.161.16.83 |
| 100.0 | vless | 6.4 | 2.6 | 20.0 | 14.9 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 142.202.49.103 |
| 100.0 | vless | 6.9 | 4.6 | 20.0 | 14.83 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 185.230.230.16 |
| 100.0 | shadowsocks | 10.1 | 0.6 | 20.0 | 14.98 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.91.100.83 |
| 100.0 | vless | 10.3 | 0.3 | 20.0 | 14.99 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 176.116.33.7 |
| 100.0 | shadowsocks | 11.7 | 1.7 | 20.0 | 14.94 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.86.135.183 |
| 100.0 | vless | 11.9 | 7.2 | 20.0 | 14.73 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 173.232.186.34 |
| 100.0 | vless | 12.1 | 1.3 | 20.0 | 14.95 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 38.91.101.25 |
| 100.0 | vless | 13.5 | 2.9 | 20.0 | 14.89 | 8.27 | 9.72 | 15.0 | Au1rxx-base64 | 173.232.186.7 |
| 100.0 | shadowsocks | 13.6 | 2.2 | 20.0 | 14.92 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.86.135.113 |
| 100.0 | shadowsocks | 13.9 | 0.6 | 20.0 | 14.98 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.91.101.4 |
| 100.0 | shadowsocks | 14.0 | 2.2 | 20.0 | 14.92 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.86.135.38 |
| 100.0 | shadowsocks | 14.1 | 1.2 | 20.0 | 14.95 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.91.100.222 |
| 100.0 | shadowsocks | 14.4 | 2.0 | 20.0 | 14.92 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.91.100.66 |
| 100.0 | shadowsocks | 14.6 | 1.9 | 20.0 | 14.93 | 10.0 | 9.59 | 15.0 | mheidari-all | 45.86.51.18 |
| 100.0 | shadowsocks | 14.7 | 1.4 | 20.0 | 14.95 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.91.101.105 |
| 100.0 | shadowsocks | 14.9 | 1.0 | 20.0 | 14.96 | 10.0 | 9.59 | 15.0 | mheidari-all | 67.220.85.198 |
| 100.0 | shadowsocks | 15.0 | 1.1 | 20.0 | 14.96 | 10.0 | 9.59 | 15.0 | mheidari-all | 38.86.135.35 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.984 | 258 | 1992 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.957 | 186 | 8302 | prefer |
| mheidari-all | 0.965 | 0.888 | 356 | 17165 | prefer |
| 0xRadikal-all | 0.335 | 1.0 | 1 | 12723 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| ninja-vless | 0.325 | 1.0 | 1 | 1757 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4916 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1992 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 14097 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4814 | observe |
| barry-far-vless | 0.255 | None | 0 | 5102 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4624 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 50 |
| 204 | all-targets-unavailable | - | 3 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 6 | 3 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
