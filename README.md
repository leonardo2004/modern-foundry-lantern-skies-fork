# Tinkers Construct (Unofficial port)

[![Discord](https://img.shields.io/badge/Discord-LeoTL-5865F2?logo=discord&logoColor=white)](https://discord.gg/GMufGMhBe9)

> **Lantern Skies fork.** This branch is the build used by the [Create: Lantern Skies](https://www.curseforge.com/minecraft/mc-mods/modern-foundry-lantern-skies-fork) modpack: casting speed and faucet flow follow each metal's temperature, Polymorph compatibility, and the pack's branding on the logo and book covers. Original port by kipawepro, original mod by SlimeKnights (MIT).

**This is an unofficial port of Tinkers' Construct. It is not developed, approved, or supported by SlimeKnights.**

Tinkers Construct (Unofficial port) brings the Tinkers' Construct experience to **Minecraft 1.21.1 on NeoForge**.

## Features and New Features

- Modular tools, weapons, shields, **~~and armor~~ (only with coarm, still in development)**
- Smelting, alloying, casting, and molten metals
- Custom materials, traits, and modifiers
- Optional Create integration for ores, fluids, pipes, and tanks and others things under development
- Additional compatibility with Sable and Create Aeronautics

![Tinkers' X Create](https://cdn.modrinth.com/data/3xgZFdrY/images/b71e9b23012af037d092f87059324ef34bc11a2d.png)

Changes of this fork: see [CHANGELOG.md](CHANGELOG.md) (entries marked "Create: Lantern Skies build").

### Building this fork

```
JAVA_HOME=/path/to/jdk21 ./gradlew build -x test
```

The jar is `build/libs/TinkersConstruct-Unofficial-Port-1.21.1-<mod_version>-NeoForge.jar` (`mod_version` in `gradle.properties`). The first build downloads Gradle and the NeoForge toolchain.

## Requirements

- Minecraft 1.21.1
- NeoForge 21.1.x
- Java 21

Please report issues to this port only, not to the official Tinkers' Construct team.

## Community and support

Questions and bug reports about this fork: join the [LeoTL Discord](https://discord.gg/GMufGMhBe9). Please do not send them to SlimeKnights.

## Credits

**We used content from Modern Foundry by MajorBonghits.**


- [Modern Foundry by MajorBonghits](https://www.curseforge.com/minecraft/mc-mods/modern-foundry)
- [Tinkers' Construct and SlimeKnights](https://github.com/SlimeKnights/TinkersConstruct "Official Tinkers' Construct repository")
- [Official Tinkers' Construct page](https://www.curseforge.com/minecraft/mc-mods/tinkers-construct "Official CurseForge page")
- [Original contributors](https://github.com/SlimeKnights/TinkersConstruct/graphs/contributors "Tinkers' Construct contributors")
- [Create](https://github.com/Creators-of-Create/Create "Official Create repository")
- [Sable](https://github.com/ryanhcode/sable "Official Sable repository")

All rights and credit for the original Tinkers' Construct belong to its creators and contributors.
