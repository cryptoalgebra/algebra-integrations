# Algebra Integrations

Registry of active DEXes built on [Algebra](https://algebra.finance) — core contract addresses, pool init code hashes and subgraph endpoints, in one machine-readable file.

**41** deployments · **30** protocols · **23** networks · **8** Algebra versions

> [!NOTE]
> The source of truth is [`algebra-dexes.json`](./algebra-dexes.json). This README is generated from it by [`scripts/generate_readme.py`](./scripts/generate_readme.py) — edit the JSON, then regenerate.

## Contents

- [Deployments](#deployments)
- [Networks](#networks)
- [Init code hashes](#init-code-hashes)
- [Deployment details](#deployment-details)
- [Using the data](#using-the-data)
- [Contributing](#contributing)

## Deployments

Sorted by deployment date. Click a DEX for its full address list. 🔑 — subgraph requires a The Graph API key.

| # | DEX | Network | Algebra | Deployed | Factory | Subgraph |
|--:|-----|---------|---------|----------|---------|----------|
| 1 | [QuickSwap V3](#quickswap-v3-polygon) | Polygon | 1.0 | 2022-09-02 | `0x411b0fAcC3489691f28ad58c47006AF5E3Ab3A28` | The Graph 🔑 |
| 2 | [ZyberSwap](#zyberswap-arbitrum) | Arbitrum | 1.0 | 2023-02-20 | `0x9C2ABD632771b433E5E7507BcaA41cA3b25D8544` | The Graph 🔑 |
| 3 | [Thena](#thena-bsc) | BSC | 1.0 | 2023-02-27 | `0x306F06C147f064A010530292A1EB6737c3e378e4` | The Graph 🔑 |
| 4 | [Camelot](#camelot-arbitrum) | Arbitrum | 1.9 | 2023-06-14 | `0x1a3c9B1d2F0529D97f2afC5136Cc23e58f1FD35B` | The Graph 🔑 |
| 5 | [Lynex](#lynex-linea) | Linea | 1.9 | 2023-08-07 | `0x622b2c98123D303ae067DB4925CD6282B3A08D0F` | The Graph 🔑 |
| 6 | [Swapr](#swapr-gnosis) | Gnosis | 1.9 | 2023-09-22 | `0xA0864cCA6E114013AB0e27cbd5B6f4c8947da766` | The Graph 🔑 |
| 7 | [Swapsicle](#swapsicle-telos) | Telos | Integral 1.0 | 2023-09-25 | `0xA09BAbf9A48003ae9b9333966a8Bda94d820D0d9` | [0xGraph](https://api.telos.0xgraph.xyz/api/public/f59149ee-c99a-41d0-afe4-1c86170a98b0/subgraphs/swapsicle/analytics/prod/gn) |
| 8 | [Swapsicle](#swapsicle-mantle) | Mantle | Integral 1.0 | 2023-09-25 | `0xC848bc597903B4200b9427a3d7F61e3FF0553913` | [Self-hosted](https://subgraph-api.mantle.xyz/subgraphs/name/cryptoalgebra/analytics) |
| 9 | [Hercules](#hercules-metis) | Metis | 1.9 | 2023-10-03 | `0xC5BfA92f27dF36d268422EE314a1387bB5ffB06A` | [0xGraph](https://metisapi.0xgraph.xyz/api/public/067888d1-9438-4662-8f3e-4a65bbd440ba/subgraphs/cryptoalgebra/analytics-v2/v0.0.1/gn) |
| 10 | [QuickSwap](#quickswap-xlayer) | xLayer | 1.9 | 2024-04-09 | `0xd2480162Aa7F02Ead7BF4C127465446150D58452` | [The Graph Studio](https://api.studio.thegraph.com/query/44554/qs-xlayer-v3/version/latest) |
| 11 | [Molten](#molten-core-dao) | Core DAO | Integral 1.0 | 2024-07-10 | `0x74EfE55beA4988e7D92D03EFd8ddB8BF8b7bD597` | [Self-hosted](https://thegraph.coredao.org/subgraphs/name/glyph/analytics) |
| 12 | [Swapsicle](#swapsicle-taiko) | Taiko | Integral 1.0 | 2024-08-29 | `0xBa90FC740a95A6997306255853959Bb284cb748a` | [Goldsky](https://api.goldsky.com/api/public/project_clr6mlufzbtuy01vd012wgt5k/subgraphs/swapsicle-analytics-taiko/prod/gn) |
| 13 | [Thena Integral](#thena-integral-bsc) | BSC | Integral 1.2 | 2024-11-18 | `0x30055F87716d3DFD0E5198C27024481099fB4A98` | The Graph 🔑 |
| 14 | [Swapx](#swapx-sonic) | Sonic | Integral 1.0 | 2024-12-24 | `0x8121a3F8c4176E9765deEa0B95FA2BDfD3016794` | The Graph 🔑 |
| 15 | [W-DEX](#w-dex-polygon) | Polygon | Integral 1.2 | 2024-12-25 | `0x215fDE4B415B9Ce21DEE6CAcEfc27Aa92441C4AA` | The Graph 🔑 |
| 16 | [Henjin](#henjin-base) | Base | Integral 1.1 | 2025-01-09 | `0x4963818c35d5793D771bf8091c750b5A71eD101b` | [Goldsky](https://api.goldsky.com/api/public/project_clvwe2yydw1n701uh6yple20i/subgraphs/henjinai-base-info/1.0.3/gn) |
| 17 | [QuickSwap V4](#quickswap-v4-soneium) | Soneium | Integral 1.2 | 2025-01-10 | `0x8Ff309F68F6Caf77a78E9C20d2Af7Ed4bE2D7093` | [Goldsky](https://api.goldsky.com/api/public/project_clo2p14by0j082owzfjn47bag/subgraphs/quickswap-v4-soneium/prod/gn) |
| 18 | [Treble](#treble-base) | Base | Integral 1.2 | 2025-01-16 | `0xAC900f12fB25d514e3ccFE8572B153A9991cA4e7` | The Graph 🔑 |
| 19 | [Thirdfy](#thirdfy-base) | Base | Integral 1.2 | 2025-03-07 | `0xEFCB993e113ea8197C17c6f4959495929Be0B68e` | The Graph 🔑 |
| 20 | [QuickSwap V4](#quickswap-v4-base) | Base | Integral 1.2.1 | 2025-05-26 | `0xC5396866754799B9720125B104AE01d935Ab9C7b` | The Graph 🔑 |
| 21 | [Hydrex](#hydrex-base) | Base | Integral 1.2.1 | 2025-06-16 | `0x36077D39cdC65E1e3FB65810430E5b2c4D5fA29E` | [Self-hosted](https://analytics-subgraph.hydrex.fi/) |
| 22 | [Blackhole](#blackhole-avalanche) | Avalanche | Integral 1.2.2 | 2025-07-04 | `0x512eb749541B7cf294be882D636218c84a5e9E5F` | [Goldsky](https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/poap-subgraph-core/avax-main/gn) |
| 23 | [KittenSwap](#kittenswap-hyperliquid) | Hyperliquid | Integral 1.2.2 | 2025-08-13 | `0x5f95E92c338e6453111Fc55ee66D4AafccE661A7` | [Goldsky](https://api.goldsky.com/api/public/project_cmcxkn8h7pwwc01x30a5e6t39/subgraphs/cl-analytics-prod/v1.0.2/gn) |
| 24 | [Rooster](#rooster-plume) | Plume | Integral 1.2.2 | 2025-08-16 | `0x1eB9822d5176C88B1d4eec353fa956C896D77Df9` | [Goldsky](https://api.goldsky.com/api/public/project_cmeix03obfpwk012m74ysbe8w/subgraphs/analytics/latest/gn) |
| 25 | [Camelot AMMv4](#camelot-ammv4-arbitrum) | Arbitrum | Integral 1.2.1 | 2025-10-21 | `0xBefC4b405041c5833f53412fF997ed2f697a2f37` | The Graph 🔑 |
| 26 | [Nest](#nest-hyperliquid) | Hyperliquid | Integral 1.0 | 2025-10-30 | `0xF77Bd082c627aA54591cF2f2EaA811fd1AB3b1F3` | [Goldsky](https://api.goldsky.com/api/public/project_cmfl7yikdo9zw01x014ly6v6b/subgraphs/hypenet-nest-algebra/1.0.0/gn) |
| 27 | [Cypher](#cypher-ethereum) | Ethereum | Integral 1.2.1 | 2025-11-06 | `0xfb8Ed3485EfA29a0e4bed93351dD51B59fC4b0f0` | The Graph 🔑 |
| 28 | [Atlantis](#atlantis-monad) | Monad | Integral 1.2.2 | 2025-11-14 | `0x10253594A832f967994b44f33411940533302ACb` | [Goldsky](https://api.goldsky.com/api/public/project_cm7el13de8iu101vb81pj6zv5/subgraphs/analytics/v1.0.0/gn) |
| 29 | [Satsuma](#satsuma-citrea) | Citrea | Integral 1.2.2 | 2026-01-16 | `0x10253594A832f967994b44f33411940533302ACb` | — |
| 30 | [SparkDex](#sparkdex-flare) | Flare | Integral 1.2.2 | 2026-01-26 | `0x805488DaA81c1b9e7C5cE3f1DCeA28F21448EC6A` | [Goldsky](https://api.goldsky.com/api/public/project_cm1tgcbwdqg8b01un9jf4a64o/subgraphs/sparkdex-v4/latest/gn) |
| 31 | [Supernova](#supernova-ethereum) | Ethereum | Integral 1.2.2 | 2026-02-05 | `0x44B7fBd4D87149eFa5347c451E74B9FD18E89c55` | [Goldsky](https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/core/algebrasnmainnet/gn) |
| 32 | [QuickSwap V4](#quickswap-v4-polygon) | Polygon | Integral 1.2.2 | 2026-04-16 | `0x134c1dBE4860A9cAaf89002574fFe814772D9904` | The Graph 🔑 |
| 33 | [Theorem](#theorem-ethereum) | Ethereum | Integral 1.2.3 | 2026-04-20 | `0xd265f57c36AC60d3F7931eC5c7396966F0C246A7` | [Goldsky](https://api.goldsky.com/api/public/project_cm2cd1yfmmrav01u9b02f69vj/subgraphs/eth-analytics/latest/gn) |
| 34 | [Sheriff](#sheriff-robinhood) | Robinhood | Integral 1.2.2 | 2026-07-03 | `0x21Fd9aB06cc927E66013e89b045c26b3eDE7bB20` | [Goldsky](https://api.goldsky.com/api/public/project_cmhfvhwp1000mqkp2g91h5ej1/subgraphs/sheriff-ammv4/prod/gn) |
| 35 | [BrownFi](#brownfi-hemi) | Hemi | Integral 1.2.2 | 2026-07-22 | `0x10253594A832f967994b44f33411940533302ACb` | The Graph 🔑 |
| 36 | [Alandale](#alandale-robinhood) | Robinhood | Integral 1.0 | 2026-08-04 | `0x16494A80E08Bcb9285D87b67149d7b01774D82F8` | [Goldsky](https://api.goldsky.com/api/public/project_cms6oy9216bwr01wahoyxhk79/subgraphs/alandale-cl-mainnet/1.1.0/gn) |
| 37 | [Morpheus](#morpheus-robinhood) | Robinhood | Integral 1.2.3 | 2026-08-13 | `0x10253594A832f967994b44f33411940533302ACb` | [Goldsky](https://api.goldsky.com/api/public/project_cm8pwdzcow9bu01xm6gdhatu4/subgraphs/analytics/v1.0.0/gn) |
| 38 | [KittenSwap](#kittenswap-robinhood) | Robinhood | Integral 1.2.3 | 2026-09-04 | `0xf03875b5Ec5eAc83cab83A6c2ab17844304AA7a0` | [Goldsky](https://api.goldsky.com/api/public/project_cmtligog3luwl01y36sh55iex/subgraphs/analytics/v1.0.0/gn) |
| 39 | [Nami](#nami-base) | Base | Integral 1.2.3 | 2026-09-13 | `0xf4502A98A15e82D66d28D2381E2F3A407ea45b83` | — |
| 40 | [Nami](#nami-ethereum) | Ethereum | Integral 1.2.3 | 2026-09-13 | `0xD1Bf4A24DC17Da21410a7b047471E191eA538d43` | — |
| 41 | [Nami](#nami-robinhood) | Robinhood | Integral 1.2.3 | 2026-09-13 | `0xDeDB80903df19f9dB9b393eb66E07511CB9ABdA2` | — |

## Networks

| Network | Deployments | DEXes |
|---------|:-----------:|-------|
| Base | 6 | [Henjin](#henjin-base), [Treble](#treble-base), [Thirdfy](#thirdfy-base), [QuickSwap V4](#quickswap-v4-base), [Hydrex](#hydrex-base), [Nami](#nami-base) |
| Robinhood | 5 | [Sheriff](#sheriff-robinhood), [Alandale](#alandale-robinhood), [Morpheus](#morpheus-robinhood), [KittenSwap](#kittenswap-robinhood), [Nami](#nami-robinhood) |
| Ethereum | 4 | [Cypher](#cypher-ethereum), [Supernova](#supernova-ethereum), [Theorem](#theorem-ethereum), [Nami](#nami-ethereum) |
| Arbitrum | 3 | [ZyberSwap](#zyberswap-arbitrum), [Camelot](#camelot-arbitrum), [Camelot AMMv4](#camelot-ammv4-arbitrum) |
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

Compute the pool address off-chain with `keccak256(0xff ++ poolDeployer ++ salt ++ POOL_INIT_CODE_HASH)[12:]`, where `++` concatenates bytes. Sort token addresses so `token0 < token1`. For standard pools, the salt is `keccak256(abi.encode(token0, token1))`. For Integral custom pools, it is `keccak256(abi.encode(deployer, token0, token1))`, where `deployer` is the custom pool deployer.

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
| `0xeaa3eea3233916c82fe1281a51bd9cde844b7c4673c0714ca0028a57f5634752` | Integral 1.2.2 | [Blackhole (Avalanche)](#blackhole-avalanche), [Supernova (Ethereum)](#supernova-ethereum) |
| `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` | Integral 1.2.2, Integral 1.2.3 | [KittenSwap (Hyperliquid)](#kittenswap-hyperliquid), [Rooster (Plume)](#rooster-plume), [Atlantis (Monad)](#atlantis-monad), [Satsuma (Citrea)](#satsuma-citrea), [QuickSwap V4 (Polygon)](#quickswap-v4-polygon), [Theorem (Ethereum)](#theorem-ethereum), [Sheriff (Robinhood)](#sheriff-robinhood), [BrownFi (Hemi)](#brownfi-hemi), [Morpheus (Robinhood)](#morpheus-robinhood), [KittenSwap (Robinhood)](#kittenswap-robinhood), [Nami (Base)](#nami-base), [Nami (Ethereum)](#nami-ethereum), [Nami (Robinhood)](#nami-robinhood) |
| `0xe4894f29e2491e531db85584561de8b8869774d41313c860cf4089d80a51d8a4` | Integral 1.0 | [Nest (Hyperliquid)](#nest-hyperliquid), [Alandale (Robinhood)](#alandale-robinhood) |
| `0x28ca930dce4183e0e1f76abe6e52699579ae7beaeab98fac2b94e33c213f7d4a` | Integral 1.2.2 | [SparkDex (Flare)](#sparkdex-flare) |

## Deployment details

Grouped by network.

### Arbitrum

<a id="zyberswap-arbitrum"></a>

#### ZyberSwap · Arbitrum

Algebra **1.0** · deployed 2023-02-20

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

Algebra **1.9** · deployed 2023-06-14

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

Algebra **Integral 1.2.1** · deployed 2025-10-21

| Contract | Address |
|----------|---------|
| Factory | `0xBefC4b405041c5833f53412fF997ed2f697a2f37` |
| Pool Deployer | `0x799d2b523B515F466cc0F53512C64e91b75d23ba` |
| Swap Router | `0x4ee15342d6Deb297c3A2aA7CFFd451f788675F53` |
| Quoter | `0xFe24b2cDfF01B644995bc248bA8497467d688F7B` |
| QuoterV2 | `0x84060ea04Ce8A37F3675C53003DB8CBf91dA0bDf` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/CpFwPhB7ZBdv4MAEMqhstY36sDnTyXPbMsbMnjViBHNZ` |

[↑ back to top](#algebra-integrations)

### Avalanche

<a id="blackhole-avalanche"></a>

#### Blackhole · Avalanche

Algebra **Integral 1.2.2** · deployed 2025-07-04

| Contract | Address |
|----------|---------|
| Factory | `0x512eb749541B7cf294be882D636218c84a5e9E5F` |
| Pool Deployer | `0x9B2441037E286d5Bf9456a3BE7b5273fe28DbA1e` |
| Swap Router | `0xaBfc48e8BED7b26762745f3139555F320119709d` |
| Quoter | `0x7A88C46740fDFE446DD6Ad97cc0A94716848D214` |
| QuoterV2 | `0x3e182bcf14Be6142b9217847ec1112e3c39Eb689` |
| Init code hash | `0xeaa3eea3233916c82fe1281a51bd9cde844b7c4673c0714ca0028a57f5634752` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/poap-subgraph-core/avax-main/gn` |

<details>
<summary>Custom pool deployers (6)</summary>

- `0x0AFf494476Dc74CF7BB5Dd005c2B1fE7Be76efA2`
- `0x43c4b7BD4C173992C6711c631859A2EAC84BF8Db`
- `0x58b05074D52D1a84D8FfDAddA3c1b652e8C56994`
- `0x5D433A94A4a2aA8f9AA34D8D15692Dc2E9960584`
- `0xDcFccf2e8c4EfBba9127B80eAc76c5A122125d29`
- `0xf9221dE143A0E57c324bF2a0f281e605e845D767`

</details>

[↑ back to top](#algebra-integrations)

### BSC

<a id="thena-bsc"></a>

#### Thena · BSC

Algebra **1.0** · deployed 2023-02-27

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

Algebra **Integral 1.2** · deployed 2024-11-18

| Contract | Address |
|----------|---------|
| Factory | `0x30055F87716d3DFD0E5198C27024481099fB4A98` |
| Pool Deployer | `0x06852dC9D6E44782Dd02994C368feBc4dC1b8a17` |
| Swap Router | `0xb85Fdbb78a735584592Df49ED7cD061b01A2e6B7` |
| Quoter | `0x6cF8dD678619bDd84f5ea7d487d75970920eE83E` |
| QuoterV2 | `0x71af3B059B1dAa81eE65529bca82779EDfC3916d` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/BoHp9H2rGzVFPiqc56PJ1Gw7EPDaiHMcupsUuksMGp2K` |

[↑ back to top](#algebra-integrations)

### Base

<a id="henjin-base"></a>

#### Henjin · Base

Algebra **Integral 1.1** · deployed 2025-01-09

| Contract | Address |
|----------|---------|
| Factory | `0x4963818c35d5793D771bf8091c750b5A71eD101b` |
| Pool Deployer | `0x7bA8f4042F2f7C5C160d92Db2a264c3f69a1C959` |
| Swap Router | `0x06aDCB683DB506Db7FB6dD201D393f91EF36B20b` |
| Quoter | `0x5E87c9562D47F1d8ce7AdD4c42Fc1eC69521E367` |
| QuoterV2 | `0x6cb3DE9AA2d0c12155F7D95cE08a0b9657E2da70` |
| Init code hash | `0x4b9e4a8044ce5695e06fce9421a63b6f5c3db8a561eebb30ea4c775469e36eaf` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_clvwe2yydw1n701uh6yple20i/subgraphs/henjinai-base-info/1.0.3/gn` |

<a id="treble-base"></a>

#### Treble · Base

Algebra **Integral 1.2** · deployed 2025-01-16

| Contract | Address |
|----------|---------|
| Factory | `0xAC900f12fB25d514e3ccFE8572B153A9991cA4e7` |
| Pool Deployer | `0x19652b0d7ccddD35E9CC4aCF418556C3Dd0fd31f` |
| Swap Router | `0x347539D82A14C0A3a89769f1024774A545a151ac` |
| Quoter | `0x22FA931A5C68dD802EE31e95E90e13F26baE3263` |
| QuoterV2 | `0x1eeF51c6bc1bDf6dCF20193C76C3B9254Dc409Fe` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/8rV9EcKW8J8u6rt7t9vdCf2gCieiaEM1TiKWYxVTxa4i` |

<a id="thirdfy-base"></a>

#### Thirdfy · Base

Algebra **Integral 1.2** · deployed 2025-03-07

| Contract | Address |
|----------|---------|
| Factory | `0xEFCB993e113ea8197C17c6f4959495929Be0B68e` |
| Pool Deployer | `0x1a10A28A0Ee400B64057e3edFA778BB4b71D5e32` |
| Swap Router | `0xf84a0BdD18E3b24e0DCbf516ADcC960d09a3a5A0` |
| Quoter | `0x584741504159b0F8B2fD38932808d34a9E0604D1` |
| QuoterV2 | `0x560C6c7d89e40c8900AB41cd6dB03CAd2f614902` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/HoaAeRNtfrL7h7CMKs7UQprDhQdo7DHsAe6TaeQD6Wh8` |

<a id="quickswap-v4-base"></a>

#### QuickSwap V4 · Base

Algebra **Integral 1.2.1** · deployed 2025-05-26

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

Algebra **Integral 1.2.1** · deployed 2025-06-16

| Contract | Address |
|----------|---------|
| Factory | `0x36077D39cdC65E1e3FB65810430E5b2c4D5fA29E` |
| Pool Deployer | `0x1595A5D101d69D2a2bAB2976839cC8eeEb13Ab94` |
| Swap Router | `0x6f4bE24d7dC93b6ffcBAb3Fd0747c5817Cea3F9e` |
| Quoter | `0x85dD131EeC48416A3aFFB098140d2bf94c1934ee` |
| QuoterV2 | `0x08b46265643a5389529D6f6616FA4a0d66F13Fdb` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | Self-hosted: `https://analytics-subgraph.hydrex.fi/` |

<a id="nami-base"></a>

#### Nami · Base

Algebra **Integral 1.2.3** · deployed 2026-09-13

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

Algebra **Integral 1.2.2** · deployed 2026-01-16

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cB0E0692f2D55A17bA81c1fE5501D66774fC4A` |
| Swap Router | `0x3012E9049d05B4B5369D690114D5A5861EbB85cb` |
| Quoter | `0x03f8B4b140249Dc7B2503C928E7258CCe1d91F1A` |
| QuoterV2 | `0xa77aD9f635a3FB3bCCC5E6d1A87cB269746Aba17` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | — |

[↑ back to top](#algebra-integrations)

### Core DAO

<a id="molten-core-dao"></a>

#### Molten · Core DAO

Algebra **Integral 1.0** · deployed 2024-07-10

| Contract | Address |
|----------|---------|
| Factory | `0x74EfE55beA4988e7D92D03EFd8ddB8BF8b7bD597` |
| Pool Deployer | `0x24196b3f35E1B8313016b9f6641D605dCf48A76a` |
| Swap Router | `0x832933BA44658C50ae6152039Cd30A6f4C2432b1` |
| Quoter | `0x6DC367969b2D856070dBC56f086890DF1bB70885` |
| QuoterV2 | `0x20dA24b5FaC067930Ced329A3457298172510Fe7` |
| Init code hash | `0xf96d2474815c32e070cd63233f06af5413efc5dcb430aee4ff18cc29007c562d` |
| Subgraph | Self-hosted: `https://thegraph.coredao.org/subgraphs/name/glyph/analytics` |

[↑ back to top](#algebra-integrations)

### Ethereum

<a id="cypher-ethereum"></a>

#### Cypher · Ethereum

Algebra **Integral 1.2.1** · deployed 2025-11-06

| Contract | Address |
|----------|---------|
| Factory | `0xfb8Ed3485EfA29a0e4bed93351dD51B59fC4b0f0` |
| Pool Deployer | `0x42ac1bEf3f25C29bbE5e06eF5DF3D00eAd7cf20F` |
| Swap Router | `0x20C5893f69F635f55b0367C519F3f95e59c0b0Ab` |
| Quoter | `0x02f22D58d161d1C291ABfe88764d84120f20F723` |
| QuoterV2 | `0xeae871C4a8dD267146558C362c86805FB7e3Fd2F` |
| Init code hash | `0xa18736c3ee97fe3c96c9428c0cc2a9116facec18e84f95f9da30543f8238a782` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/8knsFRJjoEtsRECVSdxhfbvidipCMdBjXx1hQmMRujHx` |

<details>
<summary>Custom pool deployers (24)</summary>

- `0x0E67F4c6E148E79B84a16579009c3BC0d8579a34`
- `0x1b63929f0A4f0d01C2d9375B0090A3Af6c4e6eC9`
- `0x2080CE743b1b731E8228FEcd0B0C15c24e8ca631`
- `0x214Fcdd0b59374172D3e5D9A10D6fd8c44f67146`
- `0x2D9845B2Eb3A3142417CA305c5ce57327dbcB814`
- `0x4203098c4cf3551D1bB38eE9aE2f4a48313c4203`
- `0x42e84C7A052bCB6422e629982f1eb335407dD978`
- `0x478Dc624b9CFB68eD1Cea0E7B51A6279905F7FB3`
- `0x66223882A6Cf308f6e63266a7a05454db0D81Bfe`
- `0x6fB590394e9a1A899836E82e0f14698a0FDebe80`
- `0x70dA58Cf581193639255e0952a9c2A40e827846e`
- `0x7BAb834C3d2A10dF06D51839e3e19Da046B52629`
- `0x867d28D847be9b2Cc69F65FC0f764E53202992Ac`
- `0xA37fB863c78bbA299661f4f00ec53F767d7bD92C`
- `0xB0755A85503a254BE46eB40Fe5B1E4Bb315c6A69`
- `0xB9783D9Bd7022b1fCa458518dC0e10646720AcF0`
- `0xbb7792aEcA7A9195C45A571F2044E917770F99B5`
- `0xc1F5a7F825fdc8a3cc5B19cC0ea62Ab448Cc0C18`
- `0xc54e39f6602f825B87cBD34C4F044aD5c4249827`
- `0xccD3CF24279bbD0b12ab2bf3f6f73fdee1f08270`
- `0xe6A1F298C72Be7Fc3cAe7BC28ff633Ad1428c634`
- `0xebc742b6e9C63AD908675d4D25982BcebaA036B9`
- `0xf0f851430cB23De0Eeee0BafE02a85c8014d07Cf`
- `0xfD5C15037c90Cbd5286A5FC8e44f50BA444DDFd0`

</details>

<a id="supernova-ethereum"></a>

#### Supernova · Ethereum

Algebra **Integral 1.2.2** · deployed 2026-02-05

| Contract | Address |
|----------|---------|
| Factory | `0x44B7fBd4D87149eFa5347c451E74B9FD18E89c55` |
| Pool Deployer | `0x45bC0f9855A626743d57D37D989F3B9462dEbA45` |
| Swap Router | `0x72D63A5B080e1B89cC93F9B9F50cbfA5e291c8ac` |
| Quoter | `0xF9439CD803dcB11FA574bCC8421207f89B529E41` |
| QuoterV2 | `0x8217550d36823b1194b58562dAc55d7FE8EFB727` |
| Init code hash | `0xeaa3eea3233916c82fe1281a51bd9cde844b7c4673c0714ca0028a57f5634752` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm8gyxv0x02qv01uphvy69ey6/subgraphs/core/algebrasnmainnet/gn` |

<details>
<summary>Custom pool deployers (5)</summary>

- `0xC815B4E0aBAe3155F8f4F9E404f17c9Fa6928eB8`
- `0x1C798614ef4C6A8F8a1aaB25785714933E59E963`
- `0x44Acd9579650D300EbBEAc2E483b97FdCACdDDC0`
- `0xD7B7CC843331Cbdc857d5E7615d320B8B4AC090e`
- `0x42F5Ecd6497d42E093dE05BEC73E33CeB82493Da`

</details>

<a id="theorem-ethereum"></a>

#### Theorem · Ethereum

Algebra **Integral 1.2.3** · deployed 2026-04-20

| Contract | Address |
|----------|---------|
| Factory | `0xd265f57c36AC60d3F7931eC5c7396966F0C246A7` |
| Pool Deployer | `0xFe3BEcd788320465ab649015F34F7771220A88b2` |
| Swap Router | `0x50FCbF85d23aF7C91f94842FeCd83d16665d27bA` |
| Quoter | `0x69D57B9D705eaD73a5d2f2476C30c55bD755cc2F` |
| QuoterV2 | `0xB4F9b6b019E75CBe51af4425b2Fc12797e2Ee2a1` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm2cd1yfmmrav01u9b02f69vj/subgraphs/eth-analytics/latest/gn` |

<a id="nami-ethereum"></a>

#### Nami · Ethereum

Algebra **Integral 1.2.3** · deployed 2026-09-13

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

Algebra **Integral 1.2.2** · deployed 2026-01-26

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

- `0x76Cf62B93C870b80d2d3491d61A36A34339F3ff4`
- `0x89C5CA927aA9f91f4CF672C0e2D2cc69bE4B8A77`
- `0x9AebDeed7b0F7EE75CC7de4010ffb2BFa2689BEE`
- `0xbe2e4c43C3B811B1Df78b138e9a73755423f1A96`
- `0xDCB7F7eb02b12c8017e5175e10aF3917c5D6EFCD`

</details>

[↑ back to top](#algebra-integrations)

### Gnosis

<a id="swapr-gnosis"></a>

#### Swapr · Gnosis

Algebra **1.9** · deployed 2023-09-22

| Contract | Address |
|----------|---------|
| Factory | `0xA0864cCA6E114013AB0e27cbd5B6f4c8947da766` |
| Pool Deployer | `0xC1b576AC6Ec749d5Ace1787bF9Ec6340908ddB47` |
| Swap Router | `0xfFB643E73f280B97809A8b41f7232AB401a04ee1` |
| Quoter | `0xcBaD9FDf0D2814659Eb26f600EFDeAF005Eda0F7` |
| QuoterV2 | — |
| Init code hash | `0xbce37a54eab2fcd71913a0d40723e04238970e7fc1159bfd58ad5b79531697e7` |
| Subgraph | The Graph: `https://gateway-arbitrum.network.thegraph.com/api/<API_KEY>/subgraphs/id/AAA1vYjxwFHzbt6qKwLHNcDSASyr1J1xVViDH8gTMFMR` |

[↑ back to top](#algebra-integrations)

### Hemi

<a id="brownfi-hemi"></a>

#### BrownFi · Hemi

Algebra **Integral 1.2.2** · deployed 2026-07-22

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cB0E0692f2D55A17bA81c1fE5501D66774fC4A` |
| Swap Router | `0x03f8B4b140249Dc7B2503C928E7258CCe1d91F1A` |
| Quoter | `0x15fCbF9bC0797567053A8265b7E6f4eC43EA7327` |
| QuoterV2 | `0x13fcE0acbe6Fb11641ab753212550574CaD31415` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/D1UwhrB45geUZTNQ2QwrXwGEhk69iBESApJJzz378ZeS` |

[↑ back to top](#algebra-integrations)

### Hyperliquid

<a id="kittenswap-hyperliquid"></a>

#### KittenSwap · Hyperliquid

Algebra **Integral 1.2.2** · deployed 2025-08-13

| Contract | Address |
|----------|---------|
| Factory | `0x5f95E92c338e6453111Fc55ee66D4AafccE661A7` |
| Pool Deployer | `0x88813b47D2687ceA50DBfd644EeFE17294E10303` |
| Swap Router | `0x4e73E421480a7E0C24fB3c11019254edE194f736` |
| Quoter | `0x3aA96eDb755C44F3E50C5408a36abb52f28326Ba` |
| QuoterV2 | `0xc58874216AFe47779ADED27B8AAd77E8Bd6eBEBb` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmcxkn8h7pwwc01x30a5e6t39/subgraphs/cl-analytics-prod/v1.0.2/gn` |

<a id="nest-hyperliquid"></a>

#### Nest · Hyperliquid

Algebra **Integral 1.0** · deployed 2025-10-30

| Contract | Address |
|----------|---------|
| Factory | `0xF77Bd082c627aA54591cF2f2EaA811fd1AB3b1F3` |
| Pool Deployer | `0x3842CE04380B8655A3A47Ed87eA0D311ADCa161F` |
| Swap Router | `0xaA26B8e5Cadd04430c32787eCC3AA325e99681e9` |
| Quoter | `0x89C3aB4F5342498e9EdAC5C43C07e9Bd9AE4DB78` |
| QuoterV2 | `0xBea20609A4772311c5b81F814Cd4f9ECaEF5DFAd` |
| Init code hash | `0xe4894f29e2491e531db85584561de8b8869774d41313c860cf4089d80a51d8a4` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmfl7yikdo9zw01x014ly6v6b/subgraphs/hypenet-nest-algebra/1.0.0/gn` |

[↑ back to top](#algebra-integrations)

### Linea

<a id="lynex-linea"></a>

#### Lynex · Linea

Algebra **1.9** · deployed 2023-08-07

| Contract | Address |
|----------|---------|
| Factory | `0x622b2c98123D303ae067DB4925CD6282B3A08D0F` |
| Pool Deployer | `0x9A89490F1056A7BC607EC53F93b921fE666A2C48` |
| Swap Router | `0x3921e8cb45B17fC029A0a6dE958330ca4e583390` |
| Quoter | `0x851d97Fd7823E44193d227682e32234ef8CaC83e` |
| QuoterV2 | `0xcE829655b864E56fc34B783874cf9590053A0640` |
| Init code hash | `0xc65e01e65f37c1ec2735556a24a9c10e4c33b2613ad486dd8209d465524bc3f4` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/kp36LsTE4QKaMJUbBLg56gzLfYQF3GzJbcbwbM2qn49` |

[↑ back to top](#algebra-integrations)

### Mantle

<a id="swapsicle-mantle"></a>

#### Swapsicle · Mantle

Algebra **Integral 1.0** · deployed 2023-09-25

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

Algebra **1.9** · deployed 2023-10-03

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

Algebra **Integral 1.2.2** · deployed 2025-11-14

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cB0E0692f2D55A17bA81c1fE5501D66774fC4A` |
| Swap Router | `0x3012E9049d05B4B5369D690114D5A5861EbB85cb` |
| Quoter | `0x03f8B4b140249Dc7B2503C928E7258CCe1d91F1A` |
| QuoterV2 | `0xa77aD9f635a3FB3bCCC5E6d1A87cB269746Aba17` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm7el13de8iu101vb81pj6zv5/subgraphs/analytics/v1.0.0/gn` |

[↑ back to top](#algebra-integrations)

### Plume

<a id="rooster-plume"></a>

#### Rooster · Plume

Algebra **Integral 1.2.2** · deployed 2025-08-16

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

- `0x21f5125D8E89591F5D77E120e13E9693C0a43Cf2`

</details>

[↑ back to top](#algebra-integrations)

### Polygon

<a id="quickswap-v3-polygon"></a>

#### QuickSwap V3 · Polygon

Algebra **1.0** · deployed 2022-09-02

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

Algebra **Integral 1.2** · deployed 2024-12-25

| Contract | Address |
|----------|---------|
| Factory | `0x215fDE4B415B9Ce21DEE6CAcEfc27Aa92441C4AA` |
| Pool Deployer | `0x0b643D3A5903ED89921b85c889797dd9887125Ad` |
| Swap Router | `0x8dcAc06A65bBE5B9b43368B6301598195A2C8c5a` |
| Quoter | `0xf458330A8556B7578efD71Db41551b874FB8C96D` |
| QuoterV2 | `0x4947914a8Ac07a21f647409157c6Bafe7bdB5403` |
| Init code hash | `0xb3fc09be5eb433d99b1ec89fd8435aaf5ffea75c1879e19028aa2414a14b3c85` |
| Subgraph | The Graph: `https://gateway.thegraph.com/api/<API_KEY>/subgraphs/id/GRjn45pSybSFfpht8CgZdJ2XDGexcVcWEfMgKjwo7WwA` |

<a id="quickswap-v4-polygon"></a>

#### QuickSwap V4 · Polygon

Algebra **Integral 1.2.2** · deployed 2026-04-16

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

Algebra **Integral 1.2.2** · deployed 2026-07-03

| Contract | Address |
|----------|---------|
| Factory | `0x21Fd9aB06cc927E66013e89b045c26b3eDE7bB20` |
| Pool Deployer | `0x9ac30D72168a4498aE5C80226F4d3C86278e8f80` |
| Swap Router | `0xCb0615a1478838DeA20E57447309be97f45DcA0f` |
| Quoter | `0xeEA5857350f1f3dD441412F7Be5651d0A6565C38` |
| QuoterV2 | `0x5D41429545517317A46B1FA90012423469Debba6` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmhfvhwp1000mqkp2g91h5ej1/subgraphs/sheriff-ammv4/prod/gn` |

<a id="alandale-robinhood"></a>

#### Alandale · Robinhood

Algebra **Integral 1.0** · deployed 2026-08-04

| Contract | Address |
|----------|---------|
| Factory | `0x16494A80E08Bcb9285D87b67149d7b01774D82F8` |
| Pool Deployer | `0x2FAdF533d9A098310007978730554F842547FC5F` |
| Swap Router | `0x8971d5A8F950F021e97583855925B021bfaE2b35` |
| Quoter | `0x4d6685147D7b118Eac7C2616897c21f13F4e60Cc` |
| QuoterV2 | `0x58b90bA087fAa948128F84cFCfCBfB04639e0FE1` |
| Init code hash | `0xe4894f29e2491e531db85584561de8b8869774d41313c860cf4089d80a51d8a4` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cms6oy9216bwr01wahoyxhk79/subgraphs/alandale-cl-mainnet/1.1.0/gn` |

<a id="morpheus-robinhood"></a>

#### Morpheus · Robinhood

Algebra **Integral 1.2.3** · deployed 2026-08-13

| Contract | Address |
|----------|---------|
| Factory | `0x10253594A832f967994b44f33411940533302ACb` |
| Pool Deployer | `0xd7cB0E0692f2D55A17bA81c1fE5501D66774fC4A` |
| Swap Router | `0x03f8B4b140249Dc7B2503C928E7258CCe1d91F1A` |
| Quoter | `0x15fCbF9bC0797567053A8265b7E6f4eC43EA7327` |
| QuoterV2 | `0x13fcE0acbe6Fb11641ab753212550574CaD31415` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cm8pwdzcow9bu01xm6gdhatu4/subgraphs/analytics/v1.0.0/gn` |

<a id="kittenswap-robinhood"></a>

#### KittenSwap · Robinhood

Algebra **Integral 1.2.3** · deployed 2026-09-04

| Contract | Address |
|----------|---------|
| Factory | `0xf03875b5Ec5eAc83cab83A6c2ab17844304AA7a0` |
| Pool Deployer | `0x45362763166CfED6174d312Fa1449EA1FC37988a` |
| Swap Router | `0x7064C7Bb85979f008212877c4CE41285ddf5374C` |
| Quoter | `0x1C4cbb62e18CF9C137c5D85096b5bC7819082691` |
| QuoterV2 | `0xC45E0e18A82670A6Dd1D19b5D6CC7a4314B3E07d` |
| Init code hash | `0x62441ebe4e4315cf3d49d5957f94d66b253dbabe7006f34ad7f70947e60bf15c` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_cmtligog3luwl01y36sh55iex/subgraphs/analytics/v1.0.0/gn` |

<a id="nami-robinhood"></a>

#### Nami · Robinhood

Algebra **Integral 1.2.3** · deployed 2026-09-13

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

Algebra **Integral 1.2** · deployed 2025-01-10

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

Algebra **Integral 1.0** · deployed 2024-12-24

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

Algebra **Integral 1.0** · deployed 2024-08-29

| Contract | Address |
|----------|---------|
| Factory | `0xBa90FC740a95A6997306255853959Bb284cb748a` |
| Pool Deployer | `0xb68b27a1c93A52d698EecA5a759E2E4469432C09` |
| Swap Router | `0x6e497DbaC6a91CAeF4De3C6432838d25fC377a9e` |
| Quoter | `0x2939E1c0DC976b4adE181CAFDfDC76F39f837F16` |
| QuoterV2 | `0x19424CBE5079825984Ba414A7ee34402D69f1FF5` |
| Init code hash | `0xf96d2474815c32e070cd63233f06af5413efc5dcb430aee4ff18cc29007c562d` |
| Subgraph | Goldsky: `https://api.goldsky.com/api/public/project_clr6mlufzbtuy01vd012wgt5k/subgraphs/swapsicle-analytics-taiko/prod/gn` |

[↑ back to top](#algebra-integrations)

### Telos

<a id="swapsicle-telos"></a>

#### Swapsicle · Telos

Algebra **Integral 1.0** · deployed 2023-09-25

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

Algebra **1.9** · deployed 2024-04-09

| Contract | Address |
|----------|---------|
| Factory | `0xd2480162Aa7F02Ead7BF4C127465446150D58452` |
| Pool Deployer | `0x56c2162254b0E4417288786eE402c2B41d4e181e` |
| Swap Router | `0x4B9f4d2435Ef65559567e5DbFC1BbB37abC43B57` |
| Quoter | `0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270` |
| QuoterV2 | `0x4857Dfd11c712e862eC362cEee29F7974B70EfcD` |
| Init code hash | `0xbce37a54eab2fcd71913a0d40723e04238970e7fc1159bfd58ad5b79531697e7` |
| Subgraph | The Graph Studio: `https://api.studio.thegraph.com/query/44554/qs-xlayer-v3/version/latest` |

[↑ back to top](#algebra-integrations)

## Using the data

### Example entry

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
    "quoterV2": null,               // or a contract address
    "customPoolDeployers": null     // or an array of contract addresses
  },
  "subgraph": null                  // or a URL, with <API_KEY> for The Graph gateway
}
```

### Examples

Fetch the raw file:

```bash
curl -fsSL https://raw.githubusercontent.com/cryptoalgebra/algebra-integrations/main/algebra-dexes.json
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
by_factory = {
    (d["network"], d["addresses"]["factory"].lower()): d for d in dexes
}
```

## Contributing

1. Add or edit an entry in `algebra-dexes.json` (keep the array sorted by `deployedAt`).
2. Regenerate the README:

   ```bash
   python scripts/generate_readme.py
   ```

3. Commit both files.
