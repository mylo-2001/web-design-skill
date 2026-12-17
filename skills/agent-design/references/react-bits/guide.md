# React Bits

An open-source library of **237 animated React components**. Not a design system — a collection of self-contained effects you copy into a project and own outright.

All 237 names were compared with the live site on 2026-12-17: none missing.

Docs: <https://reactbits.dev> · Repo: `DavidHDev/react-bits`

## Installing a component

Components are copied into the codebase, not added as a dependency:

```bash
npx shadcn@latest add @react-bits/<Component>-<variant>
```

Four variants; pick the one matching the target project:

| Variant | Language | Styling |
|---|---|---|
| `TS-TW` | TypeScript | Tailwind |
| `TS-CSS` | TypeScript | plain CSS |
| `JS-TW` | JavaScript | Tailwind |
| `JS-CSS` | JavaScript | plain CSS |

Example: `npx shadcn@latest add @react-bits/BlurText-TS-TW`

`jsrepo` is also supported. Each component's page on reactbits.dev carries a copy-ready command and its props.

## Licence — read before recommending

**MIT + Commons Clause.** Commercial use in a product is fine. What is forbidden:

> you may not **sell, sublicense, or redistribute the components themselves** — alone, bundled, or ported.

So: shipping a site that uses Aurora is fine. Publishing a component pack that repackages it is not. Flag this if the user is building something to distribute.

## Catalog

Names are exact and case-sensitive.

### Text animations (32)
`ASCIIText` `BlurText` `CircularText` `CountUp` `CurvedLoop` `DecryptedText`
`DepthText` `EchoText` `FallingText` `FoldText` `FuzzyText` `GlitchText`
`GradientText` `MaskedHeading` `ParticleText` `RotatingText` `ScrambledText`
`ScrollFloat` `ScrollReveal` `ScrollVelocity` `ShinyText` `Shuffle`
`SplitFlapText` `SplitText` `StrokeText` `TextCursor` `TextLoop` `TextPressure`
`TextType` `TrueFocus` `VariableProximity` `WarpText`

### Animations & cursors (36)
`AnimatedContent` `Antigravity` `BlobCursor` `ClickSpark` `Crosshair` `Cubes`
`CursorGrid` `ElasticMesh` `ElectricBorder` `FadeContent` `GhostCursor`
`GlareHover` `GradualBlur` `HalftoneReveal` `ImageTrail` `LaserFlow` `LogoLoop`
`MagicRings` `Magnet` `MagnetLines` `MetaBalls` `MetallicPaint` `Noise`
`OrbitImages` `PixelTrail` `PixelTransition` `Ribbons` `RippleDistortion`
`ScrollExpand` `ShapeBlur` `SplashCursor` `StarBorder` `StickerPeel` `Strands`
`SwarmCursor` `TargetCursor`

### UI components (44)
`AccordionGallery` `AnimatedList` `BorderGlow` `BounceCards` `BubbleMenu`
`CardNav` `CardSwap` `Carousel` `ChromaGrid` `CircularGallery` `Counter`
`CurvedInput` `DecayCard` `DepthCarousel` `Dock` `DomeGallery` `DriftWall`
`ElasticSlider` `FlowingMenu` `FluidGlass` `FlyingPosters` `Folder` `GlassIcons`
`GlassSurface` `GooeyNav` `InfiniteMenu` `Lanyard` `LineSidebar` `MagicBento`
`Masonry` `ModelViewer` `MorphSlider` `OptionWheel` `PillNav` `PixelCard`
`ProfileCard` `ReflectiveCard` `ScrollStack` `SpecularButton` `SpotlightCard`
`Stack` `StaggeredMenu` `Stepper` `TiltedCard`

### Backgrounds (53)
`AcidSquares` `Aurora` `Balatro` `Ballpit` `Beams` `ColorBends` `DarkVeil`
`Dither` `DotField` `DotGrid` `EvilEye` `FaultyTerminal` `Ferrofluid`
`FloatingLines` `Galaxy` `GradientBlinds` `GradientWaves` `Grainient`
`GridDistortion` `GridMotion` `GridScan` `Hyperspeed` `Iridescence`
`LetterGlitch` `LightPillar` `LightRays` `LightTunnel` `Lightfall` `Lightning`
`LineWaves` `LiquidChrome` `LiquidEther` `MoltenMetal` `Orb` `Particles`
`PixelBlast` `PixelSnow` `Plasma` `PlasmaWave` `Prism` `PrismaticBurst` `Radar`
`RippleGrid` `Scanner` `ShapeGrid` `SideRays` `Silk` `SlicedWaves` `SoftAurora`
`Threads` `Topography` `Waves` `WebThreads`

### Added since the first list (checked 2026-12-16)
Text (1): `TechText`
Animations & cursors (6): `CrystalizedBall` `DitherVeil` `ElectricLogo` `GlowCursor` `NeonLogo` `PixelSwap`
UI components (4): `CircularCarousel` `FlexCarousel` `HoloCard` `InfiniteSpiral`
Backgrounds (12): `AeroShards` `CRTWarp` `FluxLines` `GhostFibers` `GradientASCII` `Heatwave` `HoloMosaic` `LineSpiral` `MicroSlats` `NeonGlyphs` `PatternWaves` `ShapeWaves`

**Micro — a new category of small controls (50):**
`ActivityRibbon` `AgentGate` `AgentRelay` `BellToggle` `BranchedMenu` `CallChip` `ChapterRail`
`CodeSlots` `CometDial` `ContextMeter` `DodgeField` `FlipCard` `FocusLens` `FolderFloat`
`FoldSend` `FuseButton` `GhostComplete` `GlideSelect` `HoldButton` `JellyRadio` `KeyReveal`
`LatticeLoader` `MentionDeck` `PaperCrumple` `PeekRating` `PinCluster` `PromptBar` `PulseHeart`
`RefineFrame` `RewriteDiff` `RubberSegment` `ScrubField` `Shredder` `SignalOrb` `SlideCommit`
`SlingButton` `SloshGauge` `SourceStack` `SpringCheck` `SquishSwitch` `StatusMark` `SwipeRow`
`SwipeToast` `TearTicket` `ThoughtLine` `TimeWheel` `TrimRange` `VoicePill` `WakeSlider`
`WarmTooltip`

Micro parts by job: forms `CodeSlots` `ScrubField` `TimeWheel` `SpringCheck` `GlideSelect`; safe actions `HoldButton`
`SlideCommit` `FuseButton` `SwipeRow`; chat and agents `PromptBar` `ThoughtLine` `CallChip` `AgentGate` `RewriteDiff`
`SourceStack` `ContextMeter`. Rules for those patterns: `design-terms` catalogue XIII. **React Bits Pro** is a separate
paid library (blocks, app screens, templates): never present its names as free.

## Choosing well

**React only.** Several components are WebGL/Three.js or canvas-based — they do not port to a plain-HTML project by copying JSX. For a non-React codebase, read the component for its *technique* and reimplement, rather than pretending it drops in.

**Backgrounds are expensive.** Most of the 53 run a shader or particle loop every frame. One per page, never behind text that must stay readable, and always paired with a `prefers-reduced-motion` bail-out — none of them ship that decision for you.

**Prefer the plainest thing that works.** These components are memorable precisely because they are rare. A page carrying `Aurora` plus `SplashCursor` plus `TextPressure` reads as a demo, not a product. Pick one focal effect.

**Existing motion first.** In a project already using GSAP or ScrollTrigger, adding a React Bits component often means a second animation runtime on the page. Check what is already there (`gsap-*` skills) before introducing another.

## Related skills

The same project ships four skills about animation craft, installed alongside this one:

- `apple-design` — fluid, physical motion; springs, gestures, interruptibility
- `find-animation-opportunities` — where motion is missing and worth adding
- `improve-animations` — audit existing motion, produce a fix plan
- `review-animations` — review a diff's animations against a high craft bar

Use those for judgment about motion; use this one to find the component.
