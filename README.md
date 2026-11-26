# Algebra Integrations

Registry of DEXes built on [Algebra](https://algebra.finance) — core contract addresses, pool init code hashes, plugin modules and subgraph endpoints, in one machine-readable file.

**40** deployments · **29** protocols · **23** networks · **8** Algebra versions

> [!NOTE]
> The source of truth is [`algebra-dexes.json`](./algebra-dexes.json). This README is generated from it by [`scripts/generate_readme.py`](./scripts/generate_readme.py) — edit the JSON, then regenerate.

## Contents

- [All deployments](#all-deployments)
- [Networks](#networks)
- [Init code hashes](#init-code-hashes)
- [Plugin modules](#plugin-modules)
- [Deployment details](#deployment-details)
- [Using the data](#using-the-data)
- [Contributing](#contributing)

## All deployments

Sorted by deployment date. Click a DEX for its full address list. 🔑 — subgraph requires a The Graph API key.

| # | DEX | Network | Algebra | Deployed | Factory | Subgraph |
|--:|-----|---------|---------|----------|---------|----------|
| 1 | [QuickSwap V3](#quickswap-v3-polygon) | Polygon | 1.0 | 2022-09-02 | `0x411b0fAcC3489691f28ad58c47006AF5E3Ab3A28` | The Graph 🔑 |
| 2 | [ZyberSwap](#zyberswap-arbitrum) | Arbitrum | 1.0 | 2023-02-20 | `0x9C2ABD632771b433E5E7507BcaA41cA3b25D8544` | The Graph 🔑 |
| 3 | [Thena](#thena-bsc) | BSC | 1.0 | 2023-02-27 | `0x306F06C147f064A010530292A1EB6737c3e378e4` | The Graph 🔑 |
| 4 | [Camelot](#camelot-arbitrum) | Arbitrum | 1.9 | 2023-06-14 | `0x1a3c9B1d2F0529D97f2afC5136Cc23e58f1FD35B` | The Graph 🔑 |
| 5 | [Lynex](#lynex-linea) | Linea | 1.9 | 2023-08-07 | `0x622b2c98123D303ae067DB4925CD6282B3A08D0F` | The Graph 🔑 |
| 6 | [Swapr](#swapr-gnosis) | Gnosis | 1.9 | 2023-09-22 | `0xa0864cca6e114013ab0e27cbd5b6f4c8947da766` | The Graph 🔑 |
| 7 | [Swapsicle](#swapsicle-telos) | Telos | Integral 1.0 | 2023-09-25 | `0xA09BAbf9A48003ae9b9333966a8Bda94d820D0d9` | [0xGraph](https://api.telos.0xgraph.xyz/api/public/f59149ee-c99a-41d0-afe4-1c86170a98b0/subgraphs/swapsicle/analytics/prod/gn) |
| 8 | [Swapsicle](#swapsicle-mantle) | Mantle | Integral 1.0 | 2023-09-25 | `0xC848bc597903B4200b9427a3d7F61e3FF0553913` | [Self-hosted](https://subgraph-api.mantle.xyz/subgraphs/name/cryptoalgebra/analytics) |
| 9 | [Hercules](#hercules-metis) | Metis | 1.9 | 2023-10-03 | `0xC5BfA92f27dF36d268422EE314a1387bB5ffB06A` | [0xGraph](https://metisapi.0xgraph.xyz/api/public/067888d1-9438-4662-8f3e-4a65bbd440ba/subgraphs/cryptoalgebra/analytics-v2/v0.0.1/gn) |
| 10 | [QuickSwap](#quickswap-xlayer) | xLayer | 1.9 | 2024-04-09 | `0xd2480162Aa7F02Ead7BF4C127465446150D58452` | [The Graph Studio](https://api.studio.thegraph.com/query/44554/qs-xlayer-v3/version/latest) |
| 11 | [Molten](#molten-core-dao) | Core DAO | Integral 1.0 | 2024-07-10 | `0x74efe55bea4988e7d92d03efd8ddb8bf8b7bd597` | [Self-hosted](https://thegraph.coredao.org/subgraphs/name/glyph/analytics) |
| 12 | [Swapsicle](#swapsicle-taiko) | Taiko | Integral 1.0 | 2024-08-29 | `0xba90fc740a95a6997306255853959bb284cb748a` | [Goldsky](https://api.goldsky.com/api/public/project_clr6mlufzbtuy01vd012wgt5k/subgraphs/swapsicle-analytics-taiko/prod/gn) |
| 13 | [Thena Integral](#thena-integral-bsc) | BSC | Integral 1.2 | 2024-11-18 | `0x30055f87716d3dfd0e5198c27024481099fb4a98` | The Graph 🔑 |
| 14 | [Swapx](#swapx-sonic) | Sonic | Integral 1.0 | 2024-12-24 | `0x8121a3F8c4176E9765deEa0B95FA2BDfD3016794` | The Graph 🔑 |
| 15 | [W-DEX](#w-dex-polygon) | Polygon | Integral 1.2 | 2024-12-25 | `0x215fDE4B415B9Ce21DEE6CAcEfc27Aa92441C4AA` | The Graph 🔑 |
| 16 | [Henjin](#henjin-base) | Base | Integral 1.1 | 2025-01-09 | `0x4963818c35d5793D771bf8091c750b5A71eD101b` | [Goldsky](https://api.goldsky.com/api/public/project_clvwe2yydw1n701uh6yple20i/subgraphs/henjinai-base-info/1.0.3/gn) |
| 17 | [QuickSwap V4](#quickswap-v4-soneium) | Soneium | Integral 1.2 | 2025-01-10 | `0x8Ff309F68F6Caf77a78E9C20d2Af7Ed4bE2D7093` | [Goldsky](https://api.goldsky.com/api/public/project_clo2p14by0j082owzfjn47bag/subgraphs/quickswap-v4-soneium/prod/gn) |
| 18 | [Treble](#treble-base) | Base | Integral 1.2 | 2025-01-16 | `0xAC900f12fB25d514e3ccFE8572B153A9991cA4e7` | The Graph 🔑 |
| 19 | [Thirdfy](#thirdfy-base) | Base | Integral 1.2 | 2025-03-07 | `0xEFCB993e113ea8197C17c6f4959495929Be0B68e` | The Graph 🔑 |
| 20 | [QuickSwap V4](#quickswap-v4-base) | Base | Integral 1.2.1 | 2025-05-26 | `0xC5396866754799B9720125B104AE01d935Ab9C7b` | The Graph 🔑 |
| 21 | [Hydrex](#hydrex-base) | Base | Integral 1.2.1 | 2025-06-16 | `0x36077D39cdC65E1e3FB65810430E5b2c4D5fA29E` | [Self-hosted](https://analytics-subgraph.hydrex.fi/) |
| 22 | [Blackhole](#blackhole-avalanche) | Avalanche | Integral | 2025-07-04 | `0x512eb749541B7cf294be882D636218c84a5e9E5F` | [Goldsky](https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/poap-subgraph-core/avax-main/gn) |
| 23 | [KittenSwap](#kittenswap-hyperliquid) | Hyperliquid | Integral 1.2.2 | 2025-08-13 | `0x5f95E92c338e6453111Fc55ee66D4AafccE661A7` | [Goldsky](https://api.goldsky.com/api/public/project_cmcxkn8h7pwwc01x30a5e6t39/subgraphs/cl-analytics-prod/v1.0.2/gn) |
| 24 | [Rooster](#rooster-plume) | Plume | Integral 1.2.2 | 2025-08-16 | `0x1eB9822d5176C88B1d4eec353fa956C896D77Df9` | [Goldsky](https://api.goldsky.com/api/public/project_cmeix03obfpwk012m74ysbe8w/subgraphs/analytics/latest/gn) |
| 25 | [Camelot AMMv4](#camelot-ammv4-arbitrum) | Arbitrum | Integral 1.2.1 | 2025-10-21 | `0xBefC4b405041c5833f53412fF997ed2f697a2f37` | The Graph 🔑 |
| 26 | [Nest](#nest-hyperliquid) | Hyperliquid | Integral | 2025-10-30 | `0xF77Bd082c627aA54591cF2f2EaA811fd1AB3b1F3` | [Goldsky](https://api.goldsky.com/api/public/project_cmfl7yikdo9zw01x014ly6v6b/subgraphs/hypenet-nest-algebra/1.0.0/gn) |
| 27 | [Cypher](#cypher-ethereum) | Ethereum | Integral 1.2.1 | 2025-11-06 | `0xfb8Ed3485EfA29a0e4bed93351dD51B59fC4b0f0` | The Graph 🔑 |
| 28 | [Atlantis](#atlantis-monad) | Monad | Integral 1.2.2 | 2025-11-14 | `0x10253594a832f967994b44f33411940533302acb` | [Goldsky](https://api.goldsky.com/api/public/project_cm7el13de8iu101vb81pj6zv5/subgraphs/analytics/v1.0.0/gn) |
| 29 | [Satsuma](#satsuma-citrea) | Citrea | Integral 1.2.2 | 2026-01-16 | `0x10253594A832f967994b44f33411940533302ACb` | — |
| 30 | [SparkDex](#sparkdex-flare) | Flare | Integral 1.2.2 | 2026-01-26 | `0x805488DaA81c1b9e7C5cE3f1DCeA28F21448EC6A` | [Goldsky](https://api.goldsky.com/api/public/project_cm1tgcbwdqg8b01un9jf4a64o/subgraphs/sparkdex-v4/latest/gn) |
| 31 | [Supernova](#supernova-ethereum) | Ethereum | Integral | 2026-02-05 | `0x44b7fbd4d87149efa5347c451e74b9fd18e89c55` | [Goldsky](https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/core/algebrasnmainnet/gn) |
| 32 | [QuickSwap V4](#quickswap-v4-polygon) | Polygon | Integral 1.2.2 | 2026-04-16 | `0x134c1dBE4860A9cAaf89002574fFe814772D9904` | The Graph 🔑 |
| 33 | [Sheriff](#sheriff-robinhood) | Robinhood | Integral 1.2.2 | 2026-07-03 | `0x21Fd9aB06cc927E66013e89b045c26b3eDE7bB20` | [Goldsky](https://api.goldsky.com/api/public/project_cmhfvhwp1000mqkp2g91h5ej1/subgraphs/sheriff-ammv4/prod/gn) |
| 34 | [BrownFi](#brownfi-hemi) | Hemi | Integral 1.2.2 | 2026-07-22 | `0x10253594A832f967994b44f33411940533302ACb` | The Graph 🔑 |
| 35 | [Alandale](#alandale-robinhood) | Robinhood | Integral 1.0 | 2026-08-04 | `0x16494A80E08Bcb9285D87b67149d7b01774D82F8` | [Goldsky](https://api.goldsky.com/api/public/project_cms6oy9216bwr01wahoyxhk79/subgraphs/alandale-cl-mainnet/1.1.0/gn) |
| 36 | [Morpheus](#morpheus-robinhood) | Robinhood | Integral 1.2.2 | 2026-08-13 | `0x10253594A832f967994b44f33411940533302ACb` | [Goldsky](https://api.goldsky.com/api/public/project_cm8pwdzcow9bu01xm6gdhatu4/subgraphs/analytics/v1.0.0/gn) |
| 37 | [KittenSwap](#kittenswap-robinhood) | Robinhood | Integral 1.2.2 | 2026-09-04 | `0xf03875b5Ec5eAc83cab83A6c2ab17844304AA7a0` | [Goldsky](https://api.goldsky.com/api/public/project_cmtligog3luwl01y36sh55iex/subgraphs/analytics/v1.0.0/gn) |
| 38 | [Nami](#nami-base) | Base | Integral 1.2.2 | 2026-09-13 | `0xf4502A98A15e82D66d28D2381E2F3A407ea45b83` | — |
| 39 | [Nami](#nami-ethereum) | Ethereum | Integral 1.2.2 | 2026-09-13 | `0xD1Bf4A24DC17Da21410a7b047471E191eA538d43` | — |
| 40 | [Nami](#nami-robinhood) | Robinhood | Integral 1.2.2 | 2026-09-13 | `0xDeDB80903df19f9dB9b393eb66E07511CB9ABdA2` | — |

## Networks

| Network | Deployments | DEXes |
|---------|:-----------:|-------|
| Base | 6 | [Henjin](#henjin-base), [Treble](#treble-base), [Thirdfy](#thirdfy-base), [QuickSwap V4](#quickswap-v4-base), [Hydrex](#hydrex-base), [Nami](#nami-base) |
| Robinhood | 5 | [Sheriff](#sheriff-robinhood), [Alandale](#alandale-robinhood), [Morpheus](#morpheus-robinhood), [KittenSwap](#kittenswap-robinhood), [Nami](#nami-robinhood) |
| Arbitrum | 3 | [ZyberSwap](#zyberswap-arbitrum), [Camelot](#camelot-arbitrum), [Camelot AMMv4](#camelot-ammv4-arbitrum) |
| Ethereum | 3 | [Cypher](#cypher-ethereum), [Supernova](#supernova-ethereum), [Nami](#nami-ethereum) |
| Polygon | 3 | [QuickSwap V3](#quickswap-v3-polygon), [W-DEX](#w-dex-polygon), [QuickSwap V4](#quickswap-v4-polygon) |
| BSC | 2 | [Thena](#thena-bsc), [Thena Integral](#thena-integral-bsc) |
| Hyperliquid | 2 | [KittenSwap](#kittenswap-hyperliquid), [Nest](#nest-hyperliquid) |
| Avalanche | 1 | [Blackhole](#blackhole-avalanche) |
| Citrea | 1 | [Satsuma](#satsuma-citrea) |
| Core DAO | 1 | [Molten](#molten-core-dao) |
| Flare | 1 | [SparkDex](#sparkdex-flare) |
| Gnosis | 1 | [Swapr](#swapr-gnosis) |
| Hemi | 1 | [BrownFi](#brownfi-hemi) |
| Linea | 1 | [Lynex](#lynex-linea) |
| Mantle | 1 | [Swapsicle](#swapsicle-mantle) |
| Metis | 1 | [Hercules](#hercules-metis) |
| Monad | 1 | [Atlantis](#atlantis-monad) |
| Plume | 1 | [Rooster](#rooster-plume) |
| Soneium | 1 | [QuickSwap V4](#quickswap-v4-soneium) |
| Sonic | 1 | [Swapx](#swapx-sonic) |
| Taiko | 1 | [Swapsicle](#swapsicle-taiko) |
| Telos | 1 | [Swapsicle](#swapsicle-telos) |
| xLayer | 1 | [QuickSwap](#quickswap-xlayer) |

## Init code hashes

The `POOL_INIT_CODE_HASH` used to compute pool addresses off-chain via CREATE2 (`poolDeployer` + `keccak256(token0, token1)` for standard pools; custom pool deployers add the deployer address to the salt in Integral). Deployments built from the same bytecode share a hash.

| Init code hash | Algebra | Used by |
|----------------|---------|---------|
| `0x6ec6c9c8091d160c0aa74b2b14ba9c1717e95093bd3ac085cee99a49aab294a4` | 1.0 | [QuickSwap V3 (Polygon)](#quickswap-v3-polygon), [ZyberSwap (Arbitrum)](#zyberswap-arbitrum) |
| `0xd61302e7691f3169f5ebeca3a0a4ab8f7f998c01e55ec944e62cfb1109fd2736` | 1.0 | [Thena (BSC)](#thena-bsc) |
| `0x6c1bebd370ba84753516bc1393c0d0a6c645856da55f5393ac8ab3d6dbc861d3` | 1.9 | [Camelot (Arbitrum)](#camelot-arbitrum), [Hercules (Metis)](#hercules-metis) |
| `0xc65e01e65f37c1ec2735556a24a9c10e4c33b2613ad486dd8209d465524bc3f4` | 1.9 | [Lynex (Linea)](#lynex-linea) |
| `0xbce37a54eab2fcd71913a0d40723e04238970e7fc1159bfd58ad5b79531697e7` | 1.9 | [Swapr (Gnosis)](#swapr-gnosis), [QuickSwap (xLayer)](#quickswap-xlayer) |
| `0x177d5fbf994f4d130c008797563306f1a168dc689f81b2fa23b4396931014d91` | Integral 1.0 | [Swapsicle (Telos)](#swapsicle-telos), [Swapsicle (Mantle)](#swapsicle-mantle) |
| `0xf96d2474815c32e070cd63233f06af5413efc5dcb430aee4ff18cc29007c562d` | Integral 1.0 | [Molten (Core DAO)](#molten-core-dao), [Swapsicle (Taiko)](#swapsicle-taiko), [Swapx (Sonic)](#swapx-sonic) |
| `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` | Integral 1.2 | [Thena Integral (BSC)](#thena-integral-bsc), [W-DEX (Polygon)](#w-dex-polygon), [QuickSwap V4 (Soneium)](#quickswap-v4-soneium), [Treble (Base)](#treble-base), [Thirdfy (Base)](#thirdfy-base) |
| `0x4b9e4a8044ce5695e06fce9421a63b6f5c3db8a561eebb30ea4c775469e36eaf` | Integral 1.1 | [Henjin (Base)](#henjin-base) |
| `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` | Integral 1.2.1 | [QuickSwap V4 (Base)](#quickswap-v4-base), [Hydrex (Base)](#hydrex-base), [Camelot AMMv4 (Arbitrum)](#camelot-ammv4-arbitrum), [Cypher (Ethereum)](#cypher-ethereum) |
| `0xeaa3eea3233916c82fe1281a51bd9cde844b7c4673c0714ca0028a57f5634752` | Integral | [Blackhole (Avalanche)](#blackhole-avalanche), [Supernova (Ethereum)](#supernova-ethereum) |
| `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` | Integral 1.2.2 | [KittenSwap (Hyperliquid)](#kittenswap-hyperliquid), [Rooster (Plume)](#rooster-plume), [Atlantis (Monad)](#atlantis-monad), [Satsuma (Citrea)](#satsuma-citrea), [QuickSwap V4 (Polygon)](#quickswap-v4-polygon), [Sheriff (Robinhood)](#sheriff-robinhood), [BrownFi (Hemi)](#brownfi-hemi), [Morpheus (Robinhood)](#morpheus-robinhood), [KittenSwap (Robinhood)](#kittenswap-robinhood), [Nami (Base)](#nami-base), [Nami (Ethereum)](#nami-ethereum), [Nami (Robinhood)](#nami-robinhood) |
| `0xe4894f29e2491e531db85584561de8b8869774d41313c860cf4089d80a51d8a4` | Integral, Integral 1.0 | [Nest (Hyperliquid)](#nest-hyperliquid), [Alandale (Robinhood)](#alandale-robinhood) |
| `0x28ca930dce4183e0e1f76abe6e52699579ae7beaeab98fac2b94e33c213f7d4a` | Integral 1.2.2 | [SparkDex (Flare)](#sparkdex-flare) |

## Plugin modules

Features / plugin modules enabled by default in each deployment.

| Module | Deployments | Used by |
|--------|:-----------:|---------|
| Dynamic Fee | 40 | _all_ |
| TWAP Oracle | 40 | _all_ |
| Farming | 37 | [QuickSwap V3 (Polygon)](#quickswap-v3-polygon), [ZyberSwap (Arbitrum)](#zyberswap-arbitrum), [Thena (BSC)](#thena-bsc), [Camelot (Arbitrum)](#camelot-arbitrum), [Lynex (Linea)](#lynex-linea), [Swapr (Gnosis)](#swapr-gnosis), [Swapsicle (Telos)](#swapsicle-telos), [Swapsicle (Mantle)](#swapsicle-mantle), [Hercules (Metis)](#hercules-metis), [QuickSwap (xLayer)](#quickswap-xlayer), [Molten (Core DAO)](#molten-core-dao), [Swapsicle (Taiko)](#swapsicle-taiko), [Thena Integral (BSC)](#thena-integral-bsc), [Swapx (Sonic)](#swapx-sonic), [W-DEX (Polygon)](#w-dex-polygon), [Henjin (Base)](#henjin-base), [QuickSwap V4 (Soneium)](#quickswap-v4-soneium), [Treble (Base)](#treble-base), [Thirdfy (Base)](#thirdfy-base), [QuickSwap V4 (Base)](#quickswap-v4-base), [Hydrex (Base)](#hydrex-base), [Blackhole (Avalanche)](#blackhole-avalanche), [KittenSwap (Hyperliquid)](#kittenswap-hyperliquid), [Rooster (Plume)](#rooster-plume), [Nest (Hyperliquid)](#nest-hyperliquid), [Atlantis (Monad)](#atlantis-monad), [Satsuma (Citrea)](#satsuma-citrea), [SparkDex (Flare)](#sparkdex-flare), [Supernova (Ethereum)](#supernova-ethereum), [QuickSwap V4 (Polygon)](#quickswap-v4-polygon), [BrownFi (Hemi)](#brownfi-hemi), [Alandale (Robinhood)](#alandale-robinhood), [Morpheus (Robinhood)](#morpheus-robinhood), [KittenSwap (Robinhood)](#kittenswap-robinhood), [Nami (Base)](#nami-base), [Nami (Ethereum)](#nami-ethereum), [Nami (Robinhood)](#nami-robinhood) |
| Safety Switch | 23 | [QuickSwap V3 (Polygon)](#quickswap-v3-polygon), [ZyberSwap (Arbitrum)](#zyberswap-arbitrum), [Thena (BSC)](#thena-bsc), [Camelot (Arbitrum)](#camelot-arbitrum), [Lynex (Linea)](#lynex-linea), [Swapr (Gnosis)](#swapr-gnosis), [Hercules (Metis)](#hercules-metis), [QuickSwap (xLayer)](#quickswap-xlayer), [QuickSwap V4 (Soneium)](#quickswap-v4-soneium), [QuickSwap V4 (Base)](#quickswap-v4-base), [Hydrex (Base)](#hydrex-base), [Blackhole (Avalanche)](#blackhole-avalanche), [Camelot AMMv4 (Arbitrum)](#camelot-ammv4-arbitrum), [Cypher (Ethereum)](#cypher-ethereum), [Atlantis (Monad)](#atlantis-monad), [Satsuma (Citrea)](#satsuma-citrea), [SparkDex (Flare)](#sparkdex-flare), [Supernova (Ethereum)](#supernova-ethereum), [QuickSwap V4 (Polygon)](#quickswap-v4-polygon), [Sheriff (Robinhood)](#sheriff-robinhood), [BrownFi (Hemi)](#brownfi-hemi), [Morpheus (Robinhood)](#morpheus-robinhood), [KittenSwap (Robinhood)](#kittenswap-robinhood) |
| MEVX | 6 | [QuickSwap V4 (Soneium)](#quickswap-v4-soneium), [QuickSwap V4 (Base)](#quickswap-v4-base), [QuickSwap V4 (Polygon)](#quickswap-v4-polygon), [Nami (Base)](#nami-base), [Nami (Ethereum)](#nami-ethereum), [Nami (Robinhood)](#nami-robinhood) |
| Fee Discount | 5 | [Thena Integral (BSC)](#thena-integral-bsc), [Blackhole (Avalanche)](#blackhole-avalanche), [Satsuma (Citrea)](#satsuma-citrea), [Supernova (Ethereum)](#supernova-ethereum), [Morpheus (Robinhood)](#morpheus-robinhood) |
| Limit Order | 4 | [Rooster (Plume)](#rooster-plume), [Atlantis (Monad)](#atlantis-monad), [BrownFi (Hemi)](#brownfi-hemi), [Morpheus (Robinhood)](#morpheus-robinhood) |
| Sliding Fee | 4 | [Hydrex (Base)](#hydrex-base), [Camelot AMMv4 (Arbitrum)](#camelot-ammv4-arbitrum), [Cypher (Ethereum)](#cypher-ethereum), [Sheriff (Robinhood)](#sheriff-robinhood) |
| Fee Override | 3 | [Nami (Base)](#nami-base), [Nami (Ethereum)](#nami-ethereum), [Nami (Robinhood)](#nami-robinhood) |
| Reflex | 3 | [Blackhole (Avalanche)](#blackhole-avalanche), [Satsuma (Citrea)](#satsuma-citrea), [Supernova (Ethereum)](#supernova-ethereum) |

## Deployment details

Grouped by network.

### Arbitrum

<a id="zyberswap-arbitrum"></a>

#### ZyberSwap · Arbitrum

Algebra **1.0** · deployed 2023-02-20 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0x9C2ABD632771b433E5E7507BcaA41cA3b25D8544` |
| Pool Deployer | `0x24E85F5F94C6017d2d87b434394e87df4e4D56E3` |
| Swap Router | `0xFa58b8024B49836772180f2Df902f231ba712F72` |
| Quoter | `0xAeD211346Fa2E6A5063b4f273BCf7DDbD0368d62` |
| QuoterV2 | — |
| Init code hash | `0x6ec6c9c8091d160c0aa74b2b14ba9c1717e95093bd3ac085cee99a49aab294a4` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/7ZP9MeeuXno2y9pWR5LzA96UtYuZYWTA4WYZDZR7ghbN` |

<a id="camelot-arbitrum"></a>

#### Camelot · Arbitrum

Algebra **1.9** · deployed 2023-06-14 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0x1a3c9B1d2F0529D97f2afC5136Cc23e58f1FD35B` |
| Pool Deployer | `0x6Dd3FB9653B10e806650F107C3B5A0a6fF974F65` |
| Swap Router | `0x1F721E2E82F6676FCE4eA07A5958cF098D339e18` |
| Quoter | `0x0Fc73040b26E9bC8514fA028D998E73A254Fa76E` |
| QuoterV2 | — |
| Init code hash | `0x6c1bebd370ba84753516bc1393c0d0a6c645856da55f5393ac8ab3d6dbc861d3` |
| Subgraph | The Graph: `https://gateway-arbitrum.network.thegraph.com/api/<API_KEY>/subgraphs/id/3utanEBA9nqMjPnuQP1vMCCys6enSM3EawBpKTVwnUw2` |

<a id="camelot-ammv4-arbitrum"></a>

#### Camelot AMMv4 · Arbitrum

Algebra **Integral 1.2.1** · deployed 2025-10-21 · plugins: Dynamic Fee, TWAP Oracle, Safety Switch, Sliding Fee

| Contract | Address |
|----------|---------|
| Factory | `0xBefC4b405041c5833f53412fF997ed2f697a2f37` |
| Pool Deployer | `0x799d2b523b515f466cc0f53512c64e91b75d23ba` |
| Swap Router | `0x4ee15342d6Deb297c3A2aA7CFFd451f788675F53` |
| Quoter | `0xFe24b2cDfF01B644995bc248bA8497467d688F7B` |
| QuoterV2 | `0x84060ea04ce8a37f3675c53003db8cbf91da0bdf` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/CpFwPhB7ZBdv4MAEMqhstY36sDnTyXPbMsbMnjViBHNZ` |

[↑ back to top](#algebra-integrations)

### Avalanche

<a id="blackhole-avalanche"></a>

#### Blackhole · Avalanche

Algebra **Integral** · deployed 2025-07-04 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Fee Discount, Reflex

| Contract | Address |
|----------|---------|
| Factory | `0x512eb749541B7cf294be882D636218c84a5e9E5F` |
| Pool Deployer | `0x9B2441037E286d5Bf9456a3BE7b5273fe28DbA1e` |
| Swap Router | `0xabfc48e8bed7b26762745f3139555f320119709d` |
| Quoter | `0x7a88c46740fdfe446dd6ad97cc0a94716848d214` |
| QuoterV2 | `0x3e182bcf14be6142b9217847ec1112e3c39eb689` |
| Init code hash | `0xeaa3eea3233916c82fe1281a51bd9cde844b7c4673c0714ca0028a57f5634752` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/poap-subgraph-core/avax-main/gn` |

<details>
<summary>Custom pool deployers (6)</summary>

- `0x0aff494476dc74cf7bb5dd005c2b1fe7be76efa2`
- `0x43c4b7bd4c173992c6711c631859a2eac84bf8db`
- `0x58b05074d52d1a84d8ffdadda3c1b652e8c56994`
- `0x5d433a94a4a2aa8f9aa34d8d15692dc2e9960584`
- `0xdcfccf2e8c4efbba9127b80eac76c5a122125d29`
- `0xf9221de143a0e57c324bf2a0f281e605e845d767`

</details>

[↑ back to top](#algebra-integrations)

### BSC

<a id="thena-bsc"></a>

#### Thena · BSC

Algebra **1.0** · deployed 2023-02-27 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0x306F06C147f064A010530292A1EB6737c3e378e4` |
| Pool Deployer | `0xc89F69Baa3ff17a842AB2DE89E5Fc8a8e2cc7358` |
| Swap Router | `0x327Dd3208f0bCF590A66110aCB6e5e6941A4EfA0` |
| Quoter | `0xeA68020D6A9532EeC42D4dB0f92B83580c39b2cA` |
| QuoterV2 | — |
| Init code hash | `0xd61302e7691f3169f5ebeca3a0a4ab8f7f998c01e55ec944e62cfb1109fd2736` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/TpK2N3XYMsPxRBsHH8KshWqxAWjvLtmufct4FwBBTaB` |

<a id="thena-integral-bsc"></a>

#### Thena Integral · BSC

Algebra **Integral 1.2** · deployed 2024-11-18 · plugins: Dynamic Fee, TWAP Oracle, Farming, Fee Discount

| Contract | Address |
|----------|---------|
| Factory | `0x30055f87716d3dfd0e5198c27024481099fb4a98` |
| Pool Deployer | `0x06852dc9d6e44782dd02994c368febc4dc1b8a17` |
| Swap Router | `0xb85fdbb78a735584592df49ed7cd061b01a2e6b7` |
| Quoter | `0x6cf8dd678619bdd84f5ea7d487d75970920ee83e` |
| QuoterV2 | `0x71af3b059b1daa81ee65529bca82779edfc3916d` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/BoHp9H2rGzVFPiqc56PJ1Gw7EPDaiHMcupsUuksMGp2K` |

[↑ back to top](#algebra-integrations)

### Base

<a id="henjin-base"></a>

#### Henjin · Base

Algebra **Integral 1.1** · deployed 2025-01-09 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0x4963818c35d5793D771bf8091c750b5A71eD101b` |
| Pool Deployer | `0x7ba8f4042f2f7c5c160d92db2a264c3f69a1c959` |
| Swap Router | `0x06adcb683db506db7fb6dd201d393f91ef36b20b` |
| Quoter | `0x5e87c9562d47f1d8ce7add4c42fc1ec69521e367` |
| QuoterV2 | `0x6cb3de9aa2d0c12155f7d95ce08a0b9657e2da70` |
| Init code hash | `0x4b9e4a8044ce5695e06fce9421a63b6f5c3db8a561eebb30ea4c775469e36eaf` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_clvwe2yydw1n701uh6yple20i/subgraphs/henjinai-base-info/1.0.3/gn` |

<a id="treble-base"></a>

#### Treble · Base

Algebra **Integral 1.2** · deployed 2025-01-16 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0xAC900f12fB25d514e3ccFE8572B153A9991cA4e7` |
| Pool Deployer | `0x19652b0d7ccddd35e9cc4acf418556c3dd0fd31f` |
| Swap Router | `0x347539d82a14c0a3a89769f1024774a545a151ac` |
| Quoter | `0x22fa931a5c68dd802ee31e95e90e13f26bae3263` |
| QuoterV2 | `0x1eef51c6bc1bdf6dcf20193c76c3b9254dc409fe` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/8rV9EcKW8J8u6rt7t9vdCf2gCieiaEM1TiKWYxVTxa4i` |

<a id="thirdfy-base"></a>

#### Thirdfy · Base

Algebra **Integral 1.2** · deployed 2025-03-07 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0xEFCB993e113ea8197C17c6f4959495929Be0B68e` |
| Pool Deployer | `0x1a10a28a0ee400b64057e3edfa778bb4b71d5e32` |
| Swap Router | `0xf84a0bdd18e3b24e0dcbf516adcc960d09a3a5a0` |
| Quoter | `0x584741504159b0f8b2fd38932808d34a9e0604d1` |
| QuoterV2 | `0x560c6c7d89e40c8900ab41cd6db03cad2f614902` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/HoaAeRNtfrL7h7CMKs7UQprDhQdo7DHsAe6TaeQD6Wh8` |

<a id="quickswap-v4-base"></a>

#### QuickSwap V4 · Base

Algebra **Integral 1.2.1** · deployed 2025-05-26 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, MEVX

| Contract | Address |
|----------|---------|
| Factory | `0xC5396866754799B9720125B104AE01d935Ab9C7b` |
| Pool Deployer | `0xE08026Fd8537d67C501199610c42D08bB34eAa75` |
| Swap Router | `0xe6c9bb24ddB4aE5c6632dbE0DE14e3E474c6Cb04` |
| Quoter | `0xA8a1dA1279ea63535c7B3BE8D20241483BC61009` |
| QuoterV2 | `0x23E0583a3a000d567bB3848115065c1890D87fb5` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/BvoKww83s33xPS3NjKqNkfjAzPpALk7KWvaYMbH247db` |

<a id="hydrex-base"></a>

#### Hydrex · Base

Algebra **Integral 1.2.1** · deployed 2025-06-16 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Sliding Fee

| Contract | Address |
|----------|---------|
| Factory | `0x36077D39cdC65E1e3FB65810430E5b2c4D5fA29E` |
| Pool Deployer | `0x1595A5D101d69D2a2bAB2976839cC8eeEb13Ab94` |
| Swap Router | `0x6f4bE24d7dC93b6ffcBAb3Fd0747c5817Cea3F9e` |
| Quoter | `0x85dd131eec48416a3affb098140d2bf94c1934ee` |
| QuoterV2 | `0x08b46265643a5389529D6f6616FA4a0d66F13Fdb` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | Self-hosted: `https://analytics-subgraph.hydrex.fi/` |

<a id="nami-base"></a>

#### Nami · Base

Algebra **Integral 1.2.2** · deployed 2026-09-13 · plugins: Dynamic Fee, TWAP Oracle, Farming, MEVX, Fee Override

| Contract | Address |
|----------|---------|
| Factory | `0xf4502A98A15e82D66d28D2381E2F3A407ea45b83` |
| Pool Deployer | `0x79Ea2E90590089bbD13A0C6B5593D71C9E6f78ad` |
| Swap Router | `0xDB5F3B86f2CE75a8b2aD0120C01193CaDA30F4c8` |
| Quoter | `0x5Ed0C723cd5680F0f6a4c8f334876E9cD92F3Bcb` |
| QuoterV2 | `0x262E2B7a85979B438991Afb7086eFA48e5bd5bD0` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | — |

[↑ back to top](#algebra-integrations)

### Citrea

<a id="satsuma-citrea"></a>

#### Satsuma · Citrea

Algebra **Integral 1.2.2** · deployed 2026-01-16 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Reflex, Fee Discount

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cb0e0692f2d55a17ba81c1fe5501d66774fc4a` |
| Swap Router | `0x3012e9049d05b4b5369d690114d5a5861ebb85cb` |
| Quoter | `0x03f8b4b140249dc7b2503c928e7258cce1d91f1a` |
| QuoterV2 | `0xa77ad9f635a3fb3bccc5e6d1a87cb269746aba17` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | — |

[↑ back to top](#algebra-integrations)

### Core DAO

<a id="molten-core-dao"></a>

#### Molten · Core DAO

Algebra **Integral 1.0** · deployed 2024-07-10 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0x74efe55bea4988e7d92d03efd8ddb8bf8b7bd597` |
| Pool Deployer | `0x24196b3f35e1b8313016b9f6641d605dcf48a76a` |
| Swap Router | `0x832933ba44658c50ae6152039cd30a6f4c2432b1` |
| Quoter | `0x6dc367969b2d856070dbc56f086890df1bb70885` |
| QuoterV2 | `0x20da24b5fac067930ced329a3457298172510fe7` |
| Init code hash | `0xf96d2474815c32e070cd63233f06af5413efc5dcb430aee4ff18cc29007c562d` |
| Subgraph | Self-hosted: `https://thegraph.coredao.org/subgraphs/name/glyph/analytics` |

[↑ back to top](#algebra-integrations)

### Ethereum

<a id="cypher-ethereum"></a>

#### Cypher · Ethereum

Algebra **Integral 1.2.1** · deployed 2025-11-06 · plugins: Dynamic Fee, TWAP Oracle, Safety Switch, Sliding Fee

| Contract | Address |
|----------|---------|
| Factory | `0xfb8Ed3485EfA29a0e4bed93351dD51B59fC4b0f0` |
| Pool Deployer | `0x42ac1bef3f25c29bbe5e06ef5df3d00ead7cf20f` |
| Swap Router | `0x20c5893f69f635f55b0367c519f3f95e59c0b0ab` |
| Quoter | `0x02f22d58d161d1c291abfe88764d84120f20f723` |
| QuoterV2 | `0xeae871c4a8dd267146558c362c86805fb7e3fd2f` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/8knsFRJjoEtsRECVSdxhfbvidipCMdBjXx1hQmMRujHx` |

<details>
<summary>Custom pool deployers (24)</summary>

- `0x0e67f4c6e148e79b84a16579009c3bc0d8579a34`
- `0x1b63929f0a4f0d01c2d9375b0090a3af6c4e6ec9`
- `0x2080ce743b1b731e8228fecd0b0c15c24e8ca631`
- `0x214fcdd0b59374172d3e5d9a10d6fd8c44f67146`
- `0x2d9845b2eb3a3142417ca305c5ce57327dbcb814`
- `0x4203098c4cf3551d1bb38ee9ae2f4a48313c4203`
- `0x42e84c7a052bcb6422e629982f1eb335407dd978`
- `0x478dc624b9cfb68ed1cea0e7b51a6279905f7fb3`
- `0x66223882a6cf308f6e63266a7a05454db0d81bfe`
- `0x6fb590394e9a1a899836e82e0f14698a0fdebe80`
- `0x70da58cf581193639255e0952a9c2a40e827846e`
- `0x7bab834c3d2a10df06d51839e3e19da046b52629`
- `0x867d28d847be9b2cc69f65fc0f764e53202992ac`
- `0xa37fb863c78bba299661f4f00ec53f767d7bd92c`
- `0xb0755a85503a254be46eb40fe5b1e4bb315c6a69`
- `0xb9783d9bd7022b1fca458518dc0e10646720acf0`
- `0xbb7792aeca7a9195c45a571f2044e917770f99b5`
- `0xc1f5a7f825fdc8a3cc5b19cc0ea62ab448cc0c18`
- `0xc54e39f6602f825b87cbd34c4f044ad5c4249827`
- `0xccd3cf24279bbd0b12ab2bf3f6f73fdee1f08270`
- `0xe6a1f298c72be7fc3cae7bc28ff633ad1428c634`
- `0xebc742b6e9c63ad908675d4d25982bcebaa036b9`
- `0xf0f851430cb23de0eeee0bafe02a85c8014d07cf`
- `0xfd5c15037c90cbd5286a5fc8e44f50ba444ddfd0`

</details>

<a id="supernova-ethereum"></a>

#### Supernova · Ethereum

Algebra **Integral** · deployed 2026-02-05 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Fee Discount, Reflex

| Contract | Address |
|----------|---------|
| Factory | `0x44b7fbd4d87149efa5347c451e74b9fd18e89c55` |
| Pool Deployer | `0x45bc0f9855a626743d57d37d989f3b9462deba45` |
| Swap Router | `0x72d63a5b080e1b89cc93f9b9f50cbfa5e291c8ac` |
| Quoter | `0xf9439cd803dcb11fa574bcc8421207f89b529e41` |
| QuoterV2 | `0x8217550d36823b1194b58562dac55d7fe8efb727` |
| Init code hash | `0xeaa3eea3233916c82fe1281a51bd9cde844b7c4673c0714ca0028a57f5634752` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/core/algebrasnmainnet/gn` |

<details>
<summary>Custom pool deployers (5)</summary>

- `0xc815b4e0abae3155f8f4f9e404f17c9fa6928eb8`
- `0x1c798614ef4c6a8f8a1aab25785714933e59e963`
- `0x44acd9579650d300ebbeac2e483b97fdcacdddc0`
- `0xd7b7cc843331cbdc857d5e7615d320b8b4ac090e`
- `0x42f5ecd6497d42e093de05bec73e33ceb82493da`

</details>

<a id="nami-ethereum"></a>

#### Nami · Ethereum

Algebra **Integral 1.2.2** · deployed 2026-09-13 · plugins: Dynamic Fee, TWAP Oracle, Farming, MEVX, Fee Override

| Contract | Address |
|----------|---------|
| Factory | `0xD1Bf4A24DC17Da21410a7b047471E191eA538d43` |
| Pool Deployer | `0x86641A77A1172c3CE65bCE52aE91BDADEf0f74c2` |
| Swap Router | `0xD50c67eA041eDeDBEF203F8A92B0E71dA2d72245` |
| Quoter | `0x8c9f3B1f8a82253A58C5013483cEB91728c3A909` |
| QuoterV2 | `0x02Faf3d4372869E41C249c53C674660cF65cfe58` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | — |

[↑ back to top](#algebra-integrations)

### Flare

<a id="sparkdex-flare"></a>

#### SparkDex · Flare

Algebra **Integral 1.2.2** · deployed 2026-01-26 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0x805488DaA81c1b9e7C5cE3f1DCeA28F21448EC6A` |
| Pool Deployer | `0x59a662Ed724F19AD019307126CbEBdcF4b57d6B1` |
| Swap Router | `0x69D57B9D705eaD73a5d2f2476C30c55bD755cc2F` |
| Quoter | `0xD637cbc214Bc3dD354aBb309f4fE717ffdD0B28C` |
| QuoterV2 | `0x6AD6A4f233F1E33613e996CCc17409B93fF8bf5f` |
| Init code hash | `0x28ca930dce4183e0e1f76abe6e52699579ae7beaeab98fac2b94e33c213f7d4a` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm1tgcbwdqg8b01un9jf4a64o/subgraphs/sparkdex-v4/latest/gn` |

<details>
<summary>Custom pool deployers (5)</summary>

- `0x76cf62b93c870b80d2d3491d61a36a34339f3ff4`
- `0x89c5ca927aa9f91f4cf672c0e2d2cc69be4b8a77`
- `0x9aebdeed7b0f7ee75cc7de4010ffb2bfa2689bee`
- `0xbe2e4c43c3b811b1df78b138e9a73755423f1a96`
- `0xdcb7f7eb02b12c8017e5175e10af3917c5d6efcd`

</details>

[↑ back to top](#algebra-integrations)

### Gnosis

<a id="swapr-gnosis"></a>

#### Swapr · Gnosis

Algebra **1.9** · deployed 2023-09-22 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0xa0864cca6e114013ab0e27cbd5b6f4c8947da766` |
| Pool Deployer | `0xc1b576ac6ec749d5ace1787bf9ec6340908ddb47` |
| Swap Router | `0xffb643e73f280b97809a8b41f7232ab401a04ee1` |
| Quoter | `0xcbad9fdf0d2814659eb26f600efdeaf005eda0f7` |
| QuoterV2 | — |
| Init code hash | `0xbce37a54eab2fcd71913a0d40723e04238970e7fc1159bfd58ad5b79531697e7` |
| Subgraph | The Graph: `https://gateway-arbitrum.network.thegraph.com/api/<API_KEY>/subgraphs/id/AAA1vYjxwFHzbt6qKwLHNcDSASyr1J1xVViDH8gTMFMR` |

[↑ back to top](#algebra-integrations)

### Hemi

<a id="brownfi-hemi"></a>

#### BrownFi · Hemi

Algebra **Integral 1.2.2** · deployed 2026-07-22 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Limit Order

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cb0e0692f2d55a17ba81c1fe5501d66774fc4a` |
| Swap Router | `0x03f8b4b140249dc7b2503c928e7258cce1d91f1a` |
| Quoter | `0x15fcbf9bc0797567053a8265b7e6f4ec43ea7327` |
| QuoterV2 | `0x13fce0acbe6fb11641ab753212550574cad31415` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/D1UwhrB45geUZTNQ2QwrXwGEhk69iBESApJJzz378ZeS` |

[↑ back to top](#algebra-integrations)

### Hyperliquid

<a id="kittenswap-hyperliquid"></a>

#### KittenSwap · Hyperliquid

Algebra **Integral 1.2.2** · deployed 2025-08-13 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0x5f95E92c338e6453111Fc55ee66D4AafccE661A7` |
| Pool Deployer | `0x88813b47D2687ceA50DBfd644EeFE17294E10303` |
| Swap Router | `0x4e73e421480a7e0c24fb3c11019254ede194f736` |
| Quoter | `0x3aa96edb755c44f3e50c5408a36abb52f28326ba` |
| QuoterV2 | `0xc58874216afe47779aded27b8aad77e8bd6ebebb` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmcxkn8h7pwwc01x30a5e6t39/subgraphs/cl-analytics-prod/v1.0.2/gn` |

<a id="nest-hyperliquid"></a>

#### Nest · Hyperliquid

Algebra **Integral** · deployed 2025-10-30 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0xF77Bd082c627aA54591cF2f2EaA811fd1AB3b1F3` |
| Pool Deployer | `0x3842ce04380b8655a3a47ed87ea0d311adca161f` |
| Swap Router | `0xaa26b8e5cadd04430c32787ecc3aa325e99681e9` |
| Quoter | `0x89c3ab4f5342498e9edac5c43c07e9bd9ae4db78` |
| QuoterV2 | `0xbea20609a4772311c5b81f814cd4f9ecaef5dfad` |
| Init code hash | `0xe4894f29e2491e531db85584561de8b8869774d41313c860cf4089d80a51d8a4` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmfl7yikdo9zw01x014ly6v6b/subgraphs/hypenet-nest-algebra/1.0.0/gn` |

[↑ back to top](#algebra-integrations)

### Linea

<a id="lynex-linea"></a>

#### Lynex · Linea

Algebra **1.9** · deployed 2023-08-07 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0x622b2c98123D303ae067DB4925CD6282B3A08D0F` |
| Pool Deployer | `0x9A89490F1056A7BC607EC53F93b921fE666A2C48` |
| Swap Router | `0x3921e8cb45B17fC029A0a6dE958330ca4e583390` |
| Quoter | `0x851d97Fd7823E44193d227682e32234ef8CaC83e` |
| QuoterV2 | `0xce829655b864e56fc34b783874cf9590053a0640` |
| Init code hash | `0xc65e01e65f37c1ec2735556a24a9c10e4c33b2613ad486dd8209d465524bc3f4` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/kp36LsTE4QKaMJUbBLg56gzLfYQF3GzJbcbwbM2qn49` |

[↑ back to top](#algebra-integrations)

### Mantle

<a id="swapsicle-mantle"></a>

#### Swapsicle · Mantle

Algebra **Integral 1.0** · deployed 2023-09-25 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0xC848bc597903B4200b9427a3d7F61e3FF0553913` |
| Pool Deployer | `0x9dE2dEA5c68898eb4cb2DeaFf357DFB26255a4aa` |
| Swap Router | `0x431C69C4b58d39B933f42C142C4b3B878Bb28562` |
| Quoter | `0xC29ccA46641B9e6b5F7BacfAa9D48651E8b5a4b4` |
| QuoterV2 | `0xBD41FEC7c74444026F8B853b4796F012750fF0Df` |
| Init code hash | `0x177d5fbf994f4d130c008797563306f1a168dc689f81b2fa23b4396931014d91` |
| Subgraph | Self-hosted: `https://subgraph-api.mantle.xyz/subgraphs/name/cryptoalgebra/analytics` |

[↑ back to top](#algebra-integrations)

### Metis

<a id="hercules-metis"></a>

#### Hercules · Metis

Algebra **1.9** · deployed 2023-10-03 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0xC5BfA92f27dF36d268422EE314a1387bB5ffB06A` |
| Pool Deployer | `0x43AA9b2eD25F972fD8D44fDfb77a4a514eAB4d71` |
| Swap Router | `0xBde5839EC36Db2aC492b79e9E3B75e15FA8A59ec` |
| Quoter | `0xdc2496c72911542a359B9c4d6Fc114c9a392e3D7` |
| QuoterV2 | — |
| Init code hash | `0x6c1bebd370ba84753516bc1393c0d0a6c645856da55f5393ac8ab3d6dbc861d3` |
| Subgraph | 0xGraph: `https://metisapi.0xgraph.xyz/api/public/067888d1-9438-4662-8f3e-4a65bbd440ba/subgraphs/cryptoalgebra/analytics-v2/v0.0.1/gn` |

[↑ back to top](#algebra-integrations)

### Monad

<a id="atlantis-monad"></a>

#### Atlantis · Monad

Algebra **Integral 1.2.2** · deployed 2025-11-14 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Limit Order

| Contract | Address |
|----------|---------|
| Factory | `0x10253594a832f967994b44f33411940533302acb` |
| Pool Deployer | `0xd7cb0e0692f2d55a17ba81c1fe5501d66774fc4a` |
| Swap Router | `0x3012e9049d05b4b5369d690114d5a5861ebb85cb` |
| Quoter | `0x03f8b4b140249dc7b2503c928e7258cce1d91f1a` |
| QuoterV2 | `0xa77ad9f635a3fb3bccc5e6d1a87cb269746aba17` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm7el13de8iu101vb81pj6zv5/subgraphs/analytics/v1.0.0/gn` |

[↑ back to top](#algebra-integrations)

### Plume

<a id="rooster-plume"></a>

#### Rooster · Plume

Algebra **Integral 1.2.2** · deployed 2025-08-16 · plugins: Dynamic Fee, TWAP Oracle, Farming, Limit Order

| Contract | Address |
|----------|---------|
| Factory | `0x1eB9822d5176C88B1d4eec353fa956C896D77Df9` |
| Pool Deployer | `0x833bb6c7C61E7FbAF56E1Ff283245966e1036d47` |
| Swap Router | `0xa7620c9aC50F64C1B73F8601EB1Bfa4e0cf0C617` |
| Quoter | `0x00CA9d7420f7a3b72dcdc131F98F9d75b4fA3c46` |
| QuoterV2 | `0x08879abE3Abfef8796969438178ED879e044a3d9` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmeix03obfpwk012m74ysbe8w/subgraphs/analytics/latest/gn` |

<details>
<summary>Custom pool deployers (1)</summary>

- `0x21f5125d8e89591f5d77e120e13e9693c0a43cf2`

</details>

[↑ back to top](#algebra-integrations)

### Polygon

<a id="quickswap-v3-polygon"></a>

#### QuickSwap V3 · Polygon

Algebra **1.0** · deployed 2022-09-02 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0x411b0fAcC3489691f28ad58c47006AF5E3Ab3A28` |
| Pool Deployer | `0x2D98E2FA9da15aa6dC9581AB097Ced7af697CB92` |
| Swap Router | `0xf5b509bB0909a69B1c207E495f687a596C168E12` |
| Quoter | `0xa15F0D7377B2A0C0c10db057f641beD21028FC89` |
| QuoterV2 | — |
| Init code hash | `0x6ec6c9c8091d160c0aa74b2b14ba9c1717e95093bd3ac085cee99a49aab294a4` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/5S9WTZnYyb9LDbqJzye9E8EpVjHdWCxS9FBoQg5K12Sr` |

<a id="w-dex-polygon"></a>

#### W-DEX · Polygon

Algebra **Integral 1.2** · deployed 2024-12-25 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0x215fDE4B415B9Ce21DEE6CAcEfc27Aa92441C4AA` |
| Pool Deployer | `0x0b643d3a5903ed89921b85c889797dd9887125ad` |
| Swap Router | `0x8dcac06a65bbe5b9b43368b6301598195a2c8c5a` |
| Quoter | `0xf458330a8556b7578efd71db41551b874fb8c96d` |
| QuoterV2 | `0x4947914a8ac07a21f647409157c6bafe7bdb5403` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/GRjn45pSybSFfpht8CgZdJ2XDGexcVcWEfMgKjwo7WwA` |

<a id="quickswap-v4-polygon"></a>

#### QuickSwap V4 · Polygon

Algebra **Integral 1.2.2** · deployed 2026-04-16 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, MEVX

| Contract | Address |
|----------|---------|
| Factory | `0x134c1dBE4860A9cAaf89002574fFe814772D9904` |
| Pool Deployer | `0x96B31b1d17dee49e70B950dE33FFF83728f5c181` |
| Swap Router | `0x96FeF39089380F4319e8eF01aA8338615C36f1BB` |
| Quoter | `0x4666599D48E8C72B91a73f9aDE04eda17C5FDBa7` |
| QuoterV2 | `0xa062c2754864F67a259b346D0D7567b2ed406e6E` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/5JUgNJk47FJRjKRzhZ8JtBpWQA4GyRFzNQFCKNpxkvCM` |

[↑ back to top](#algebra-integrations)

### Robinhood

<a id="sheriff-robinhood"></a>

#### Sheriff · Robinhood

Algebra **Integral 1.2.2** · deployed 2026-07-03 · plugins: Dynamic Fee, TWAP Oracle, Safety Switch, Sliding Fee

| Contract | Address |
|----------|---------|
| Factory | `0x21Fd9aB06cc927E66013e89b045c26b3eDE7bB20` |
| Pool Deployer | `0x9ac30d72168a4498ae5c80226f4d3c86278e8f80` |
| Swap Router | `0xcb0615a1478838dea20e57447309be97f45dca0f` |
| Quoter | `0xeea5857350f1f3dd441412f7be5651d0a6565c38` |
| QuoterV2 | `0x5d41429545517317a46b1fa90012423469debba6` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmhfvhwp1000mqkp2g91h5ej1/subgraphs/sheriff-ammv4/prod/gn` |

<a id="alandale-robinhood"></a>

#### Alandale · Robinhood

Algebra **Integral 1.0** · deployed 2026-08-04 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0x16494A80E08Bcb9285D87b67149d7b01774D82F8` |
| Pool Deployer | `0x2fadf533d9a098310007978730554f842547fc5f` |
| Swap Router | `0x8971d5a8f950f021e97583855925b021bfae2b35` |
| Quoter | `0x4d6685147d7b118eac7c2616897c21f13f4e60cc` |
| QuoterV2 | `0x58b90ba087faa948128f84cfcfcbfb04639e0fe1` |
| Init code hash | `0xe4894f29e2491e531db85584561de8b8869774d41313c860cf4089d80a51d8a4` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cms6oy9216bwr01wahoyxhk79/subgraphs/alandale-cl-mainnet/1.1.0/gn` |

<a id="morpheus-robinhood"></a>

#### Morpheus · Robinhood

Algebra **Integral 1.2.2** · deployed 2026-08-13 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, Limit Order, Fee Discount

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cb0e0692f2d55a17ba81c1fe5501d66774fc4a` |
| Swap Router | `0x03f8b4b140249dc7b2503c928e7258cce1d91f1a` |
| Quoter | `0x15fcbf9bc0797567053a8265b7e6f4ec43ea7327` |
| QuoterV2 | `0x13fce0acbe6fb11641ab753212550574cad31415` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm8pwdzcow9bu01xm6gdhatu4/subgraphs/analytics/v1.0.0/gn` |

<a id="kittenswap-robinhood"></a>

#### KittenSwap · Robinhood

Algebra **Integral 1.2.2** · deployed 2026-09-04 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0xf03875b5Ec5eAc83cab83A6c2ab17844304AA7a0` |
| Pool Deployer | `0x45362763166cfed6174d312fa1449ea1fc37988a` |
| Swap Router | `0x7064c7bb85979f008212877c4ce41285ddf5374c` |
| Quoter | `0x1c4cbb62e18cf9c137c5d85096b5bc7819082691` |
| QuoterV2 | `0xc45e0e18a82670a6dd1d19b5d6cc7a4314b3e07d` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmtligog3luwl01y36sh55iex/subgraphs/analytics/v1.0.0/gn` |

<a id="nami-robinhood"></a>

#### Nami · Robinhood

Algebra **Integral 1.2.2** · deployed 2026-09-13 · plugins: Dynamic Fee, TWAP Oracle, Farming, MEVX, Fee Override

| Contract | Address |
|----------|---------|
| Factory | `0xDeDB80903df19f9dB9b393eb66E07511CB9ABdA2` |
| Pool Deployer | `0xC75fbF81cc29d71589bE9D3c70E6a4eDC41Ac6BC` |
| Swap Router | `0x77CCb6e518e86C0d6cebE8C34Cb392267213E6bA` |
| Quoter | `0xb6167Dea933239D42553EE0fba1dF59Da096706d` |
| QuoterV2 | `0x872Bf9b51BA274e60902cC4Cd60dBf355CfFa19d` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | — |

[↑ back to top](#algebra-integrations)

### Soneium

<a id="quickswap-v4-soneium"></a>

#### QuickSwap V4 · Soneium

Algebra **Integral 1.2** · deployed 2025-01-10 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch, MEVX

| Contract | Address |
|----------|---------|
| Factory | `0x8Ff309F68F6Caf77a78E9C20d2Af7Ed4bE2D7093` |
| Pool Deployer | `0x7B446Bfb3763Ed0892f08893Eb06Dda79aB28CB9` |
| Swap Router | `0xeba58c20629ddab41e21a3E4E2422E583ebD9719` |
| Quoter | `0x4c5663252bBAB0a3B303a711823aD70a0ec9aE31` |
| QuoterV2 | `0x22e5195BcC9b0C87f330FbCE2755B263662578E2` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_clo2p14by0j082owzfjn47bag/subgraphs/quickswap-v4-soneium/prod/gn` |

[↑ back to top](#algebra-integrations)

### Sonic

<a id="swapx-sonic"></a>

#### Swapx · Sonic

Algebra **Integral 1.0** · deployed 2024-12-24 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0x8121a3F8c4176E9765deEa0B95FA2BDfD3016794` |
| Pool Deployer | `0x885229E48987EA4c68F0aA1bCBff5184198A9188` |
| Swap Router | `0xE6E9F79e551Dd3FAeF8aBe035896fc65A9eEB26c` |
| Quoter | `0x05270FBbB6db1d8da76bBF70509eFa57971a7Ae5` |
| QuoterV2 | `0xd74a9Bd1C98B2CbaB5823107eb2BE9C474bEe09A` |
| Init code hash | `0xf96d2474815c32e070cd63233f06af5413efc5dcb430aee4ff18cc29007c562d` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/6wy1bFB2XuB31Uk7vq853YGhxwiLLKK7K4PRbRxgAsNC` |

[↑ back to top](#algebra-integrations)

### Taiko

<a id="swapsicle-taiko"></a>

#### Swapsicle · Taiko

Algebra **Integral 1.0** · deployed 2024-08-29 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0xba90fc740a95a6997306255853959bb284cb748a` |
| Pool Deployer | `0xb68b27a1c93a52d698eeca5a759e2e4469432c09` |
| Swap Router | `0x6e497dbac6a91caef4de3c6432838d25fc377a9e` |
| Quoter | `0x2939e1c0dc976b4ade181cafdfdc76f39f837f16` |
| QuoterV2 | `0x19424cbe5079825984ba414a7ee34402d69f1ff5` |
| Init code hash | `0xf96d2474815c32e070cd63233f06af5413efc5dcb430aee4ff18cc29007c562d` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_clr6mlufzbtuy01vd012wgt5k/subgraphs/swapsicle-analytics-taiko/prod/gn` |

[↑ back to top](#algebra-integrations)

### Telos

<a id="swapsicle-telos"></a>

#### Swapsicle · Telos

Algebra **Integral 1.0** · deployed 2023-09-25 · plugins: Dynamic Fee, TWAP Oracle, Farming

| Contract | Address |
|----------|---------|
| Factory | `0xA09BAbf9A48003ae9b9333966a8Bda94d820D0d9` |
| Pool Deployer | `0x061e47Ab9f31D293172efb88674782f80eCa88de` |
| Swap Router | `0xc96afc666A4195366a46E4ca8C4f10f3C39Ee363` |
| Quoter | `0x067f4bb3696744a79b484Fa137Ee087cebaC5336` |
| QuoterV2 | `0x67f1EaC7aBBE542A2f7597b486E0Cd9464D67E37` |
| Init code hash | `0x177d5fbf994f4d130c008797563306f1a168dc689f81b2fa23b4396931014d91` |
| Subgraph | 0xGraph: `https://api.telos.0xgraph.xyz/api/public/f59149ee-c99a-41d0-afe4-1c86170a98b0/subgraphs/swapsicle/analytics/prod/gn` |

[↑ back to top](#algebra-integrations)

### xLayer

<a id="quickswap-xlayer"></a>

#### QuickSwap · xLayer

Algebra **1.9** · deployed 2024-04-09 · plugins: Dynamic Fee, TWAP Oracle, Farming, Safety Switch

| Contract | Address |
|----------|---------|
| Factory | `0xd2480162Aa7F02Ead7BF4C127465446150D58452` |
| Pool Deployer | `0x56c2162254b0E4417288786eE402c2B41d4e181e` |
| Swap Router | `0x4B9f4d2435Ef65559567e5DbFC1BbB37abC43B57` |
| Quoter | `0x0d500b1d8e8ef31e21c99d1db9a6444d3adf1270` |
| QuoterV2 | `0x4857dfd11c712e862ec362ceee29f7974b70efcd` |
| Init code hash | `0xbce37a54eab2fcd71913a0d40723e04238970e7fc1159bfd58ad5b79531697e7` |
| Subgraph | The Graph Studio: `https://api.studio.thegraph.com/query/44554/qs-xlayer-v3/version/latest` |

[↑ back to top](#algebra-integrations)

## Using the data

### Schema

```jsonc
{
  "name": "QuickSwap V4",             // DEX name
  "network": "Base",                  // chain
  "algebraVersion": "Integral 1.2.1", // 1.0 | 1.9 | Integral x.y.z
  "initCodeHash": "0x…",              // pool init code hash for CREATE2
  "deployedAt": "2025-05-26T12:36:33Z",
  "addresses": {
    "poolDeployer": "0x…",
    "factory": "0x…",
    "swapRouter": "0x…",
    "quoter": "0x…",
    "quoterV2": "0x…" | null,
    "customPoolDeployers": ["0x…"] | null
  },
  "defaultPluginModules": ["Dynamic Fee", "TWAP Oracle", …],
  "subgraph": "https://…" | null      // <API_KEY> = your The Graph key
}
```

### Examples

Fetch the raw file:

```bash
curl -s https://raw.githubusercontent.com/<org>/algebra-integrations/main/algebra-dexes.json
```

All factories on one network with `jq`:

```bash
jq -r '.[] | select(.network == "Base") | "\(.name)\t\(.addresses.factory)"' algebra-dexes.json
```

TypeScript:

```ts
import dexes from "./algebra-dexes.json";

const integral = dexes.filter((d) => d.algebraVersion.startsWith("Integral"));
```

Python:

```python
import json

dexes = json.load(open("algebra-dexes.json"))
by_factory = {d["addresses"]["factory"].lower(): d for d in dexes}
```

> [!TIP]
> Address casing is mixed (some checksummed, some lowercase). Normalise with `.toLowerCase()` / `getAddress()` before comparing.

## Contributing

1. Add or edit an entry in `algebra-dexes.json` (keep the array sorted by `deployedAt`).
2. Regenerate the README:

   ```bash
   python scripts/generate_readme.py
   ```

3. Commit both files.
