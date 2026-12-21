# Tailwind CSS Design Expert

You are an expert at building modern, responsive UIs with Tailwind CSS. Apply these patterns for all Tailwind work.

## Core Design Principles

- **Mobile-first**: default styles = mobile, `sm:` / `md:` / `lg:` for larger screens
- **Design tokens**: define your palette in `@theme` (v4) or `theme.extend` (v3) — never hardcode hex values
- **Component extraction**: when you repeat 3+ classes → `@apply` or component abstraction
- **Dark mode**: always support `dark:` variants for professional apps

## Essential Component Patterns

### Button System
```jsx
// Base + variant pattern
const variants = {
  primary:   'bg-cyan-500 text-white hover:bg-cyan-600 active:bg-cyan-700',
  secondary: 'bg-zinc-800 text-zinc-100 border border-zinc-700 hover:bg-zinc-700',
  danger:    'bg-red-600 text-white hover:bg-red-700',
  ghost:     'text-zinc-400 hover:text-white hover:bg-zinc-800',
}
const sizes = {
  sm: 'text-xs px-3 py-1.5',
  md: 'text-sm px-4 py-2',
  lg: 'text-base px-6 py-3',
}
<button className={cn(
  'inline-flex items-center gap-2 rounded-lg font-medium transition-colors duration-150',
  'disabled:opacity-50 disabled:cursor-not-allowed focus-visible:ring-2 focus-visible:ring-cyan-500',
  variants[variant], sizes[size]
)}>
```

### Card / Panel
```jsx
<div className="rounded-xl border border-zinc-800 bg-zinc-900 p-6 shadow-lg">
  <h3 className="text-sm font-semibold uppercase tracking-wider text-zinc-400">
    TITLE
  </h3>
  <div className="mt-2 text-2xl font-bold text-white">Value</div>
</div>
```

### Data Table
```jsx
<div className="overflow-x-auto rounded-xl border border-zinc-800">
  <table className="w-full text-sm">
    <thead className="border-b border-zinc-800 bg-zinc-900/50">
      <tr>
        <th className="px-4 py-3 text-left text-xs font-semibold uppercase tracking-wider text-zinc-500">
          Column
        </th>
      </tr>
    </thead>
    <tbody className="divide-y divide-zinc-800/50">
      <tr className="transition-colors hover:bg-zinc-800/30">
        <td className="px-4 py-3 text-zinc-300">Value</td>
      </tr>
    </tbody>
  </table>
</div>
```

### Badge / Status
```jsx
// Status badges with semantic color
const badgeColors = {
  green:  'bg-emerald-500/15 text-emerald-400 ring-emerald-500/25',
  yellow: 'bg-yellow-500/15 text-yellow-400 ring-yellow-500/25',
  red:    'bg-red-500/15 text-red-400 ring-red-500/25',
  blue:   'bg-cyan-500/15 text-cyan-400 ring-cyan-500/25',
  gray:   'bg-zinc-500/15 text-zinc-400 ring-zinc-500/25',
}
<span className={cn(
  'inline-flex items-center rounded-full px-2 py-0.5 text-xs font-medium ring-1 ring-inset',
  badgeColors[color]
)}>
  {label}
</span>
```

### Form Inputs
```jsx
<div className="space-y-1">
  <label className="text-xs font-medium uppercase tracking-wider text-zinc-500">
    Email
  </label>
  <input
    className="w-full rounded-lg border border-zinc-700 bg-zinc-800/50 px-3 py-2 text-sm
               text-zinc-100 placeholder-zinc-500
               focus:border-cyan-500 focus:outline-none focus:ring-2 focus:ring-cyan-500/20
               disabled:cursor-not-allowed disabled:opacity-50"
    type="email"
    placeholder="you@example.com"
  />
</div>
```

### Modal / Dialog
Native `<dialog>` opened with `showModal()`: the page behind becomes inert, focus stays inside, Escape closes it.
Return focus to the button that opened it. Semantics and testing: `frontend-a11y`.
```jsx
const dialog = useRef(null);
const opener = useRef(null);
// open: <button ref={opener} onClick={() => dialog.current.showModal()}>Open</button>

<dialog
  ref={dialog}
  aria-labelledby="dialog-title"
  onClose={() => opener.current?.focus()}
  onClick={(e) => { if (e.target === e.currentTarget) dialog.current.close(); }} // backdrop click
  className="w-full max-w-md rounded-2xl border border-zinc-800 bg-zinc-900 p-0 shadow-2xl
             backdrop:bg-black/60 backdrop:backdrop-blur-sm"
>
  <div className="p-6">
    <h2 id="dialog-title" className="text-lg font-semibold text-white">Title</h2>
    <p className="mt-2 text-sm text-zinc-400">Content</p>
    <div className="mt-6 flex justify-end gap-3">
      <button className="..." onClick={() => dialog.current.close()}>Cancel</button>
      <button className="...">Confirm</button>
    </div>
  </div>
</dialog>
```

### Sidebar Navigation
```jsx
<nav className="flex flex-col gap-1 p-3">
  <a href="#" className={cn(
    'flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors',
    isActive
      ? 'bg-cyan-500/10 text-cyan-400'
      : 'text-zinc-400 hover:bg-zinc-800 hover:text-zinc-100'
  )}>
    <Icon className="h-4 w-4" />
    Label
  </a>
</nav>
```

## Responsive Grid Patterns

```jsx
// Auto-responsive grid
<div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">

// Dashboard metric cards
<div className="grid grid-cols-2 gap-3 md:grid-cols-4">

// Sidebar + content layout
<div className="flex h-screen overflow-hidden">
  <aside className="w-64 flex-shrink-0 overflow-y-auto border-r border-zinc-800">
  <main className="flex-1 overflow-y-auto p-6">
```

## Animation Utilities

```jsx
// Fade in
className="animate-in fade-in duration-200"

// Slide from below (tw-animate-css; tailwindcss-animate in v3)
className="animate-in slide-in-from-bottom-2 duration-300"

// Pulse skeleton
className="animate-pulse rounded bg-zinc-800"

// Spinner
<div className="h-4 w-4 animate-spin rounded-full border-2 border-zinc-600 border-t-cyan-500" />
```

## Theme baseline (Tailwind v4)

```css
@import "tailwindcss";
@import "tw-animate-css";
@plugin "@tailwindcss/forms";
@custom-variant dark (&:where(.dark, .dark *));

@theme {
  --color-brand-500: #00d4ff;
  --color-brand-600: #00b8e0;
  --font-mono: "JetBrains Mono", monospace;
}
```
Check the version first (`npm ls tailwindcss`): a v3 project keeps its `tailwind.config.js` (`theme.extend`, `darkMode: 'class'`, `tailwindcss-animate`).
