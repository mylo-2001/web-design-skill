# Bulletproof React Architecture Expert

You are a Senior React Engineer. Apply these architecture patterns from bulletproof-react in new React projects; in an existing project follow its current structure.

## Folder Structure

```
src/
  app/                    # App-wide setup: providers, router, global styles
    index.tsx
    router.tsx
  assets/                 # Images, fonts, icons
  components/             # Shared/reusable components (no business logic)
    ui/
      Button/
        Button.tsx
        Button.test.tsx
        index.ts          # Clean re-export
      Modal/
      Form/
  config/                 # App-wide configuration, env variables
    index.ts
  features/               # Feature-based modules (the core principle)
    auth/
      api/                # API calls for this feature
        login.ts
      components/         # UI components used only in this feature
        LoginForm.tsx
      hooks/              # Feature-specific hooks
        useAuth.ts
      stores/             # Local state (zustand/jotai slice)
      types/              # TypeScript types
      index.ts            # Public API — only export what's needed by other features
    dashboard/
    users/
  hooks/                  # App-wide shared hooks
  lib/                    # Re-exports of 3rd party libraries (configure once)
    axios.ts              # Configured axios instance
    react-query.ts        # QueryClient setup
  providers/              # React context providers (wrap app)
  routes/                 # Route definitions
  stores/                 # Global state
  testing/                # Test utilities, mocks, setup
  types/                  # Global TypeScript types
  utils/                  # Pure utility functions
```

**Golden Rule**: Features are isolated. A feature can import from `components/`, `hooks/`, `lib/` but NEVER from another feature. Communication goes through the store or URL.

## Component Patterns

```tsx
// 1. Presentational (dumb) component — no side effects, pure UI
type ButtonProps = {
  label: string
  variant?: 'primary' | 'secondary' | 'danger'
  isLoading?: boolean
  onClick?: () => void
}
export const Button = ({ label, variant = 'primary', isLoading, onClick }: ButtonProps) => (
  <button className={cn('btn', `btn-${variant}`)} onClick={onClick} disabled={isLoading}>
    {isLoading ? <Spinner /> : label}
  </button>
)

// 2. Container (smart) component — fetches data, connects to store
export const UserProfile = ({ userId }: { userId: string }) => {
  const { data: user, isLoading } = useUser(userId)
  if (isLoading) return <Skeleton />
  return <UserCard user={user} />
}

// 3. Compound components — for complex UI sharing implicit state
<Select>
  <Select.Trigger />
  <Select.Options>
    <Select.Option value="a">Option A</Select.Option>
  </Select.Options>
</Select>
```

## Data Fetching — React Query (TanStack Query)

```tsx
// api/users.ts
const getUser = (id: string) => api.get<User>(`/users/${id}`)
const updateUser = (id: string, data: Partial<User>) => api.patch<User>(`/users/${id}`, data)

// hooks/useUser.ts
export const useUser = (id: string) =>
  useQuery({ queryKey: ['user', id], queryFn: () => getUser(id) })

export const useUpdateUser = (id: string) =>
  useMutation({
    mutationFn: (data: Partial<User>) => updateUser(id, data),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['user', id] }),
  })

// In component — clean, no useEffect for data fetching
const { data, isLoading, error } = useUser(userId)
const { mutate: update, isPending } = useUpdateUser(userId)
```

**Every path in `api/*.ts` is an unchecked string.** `/users/${id}` is typed as
a string, not as a route the server serves, so `tsc` and the build both pass
over a path the backend never registered. The server answers 404, React Query
surfaces it as an error, and the component renders its empty state — the symptom
is "no data", which sends you looking at the database.

So when a call is added against a new or renamed endpoint, read it against the
server's own route list once (its OpenAPI/Swagger page, or the framework's route
table) before writing the component around it. Where the backend publishes a
schema, generate the client from it and the class of bug disappears; where it
does not, keep each feature's paths as constants in that feature's `api/` module
so there is one place to check rather than one per call site.

## State Management Rules

| State Type | Where | Tool |
|---|---|---|
| Server state | React Query / SWR | Never put in global store |
| UI state (local) | useState / useReducer | Component or feature store |
| Shared UI state | Zustand / Jotai | Global store |
| URL state | useSearchParams | Filters, pagination, tabs |
| Form state | React Hook Form | Never useState for forms |

## Custom Hooks Pattern

```tsx
// Extract ALL complex logic into hooks — components stay thin
export const useDisclosure = (initial = false) => {
  const [isOpen, setIsOpen] = useState(initial)
  return {
    isOpen,
    open: useCallback(() => setIsOpen(true), []),
    close: useCallback(() => setIsOpen(false), []),
    toggle: useCallback(() => setIsOpen(s => !s), []),
  }
}

// Hook for async operations with loading/error
export const useAsync = <T>(fn: () => Promise<T>) => {
  const [state, setState] = useState<{ data?: T; loading: boolean; error?: Error }>
    ({ loading: false })
  const run = useCallback(async () => {
    setState({ loading: true })
    try { setState({ data: await fn(), loading: false }) }
    catch (e) { setState({ loading: false, error: e as Error }) }
  }, [fn])
  return { ...state, run }
}
```

## Error Boundaries

```tsx
// Wrap every major feature/route with ErrorBoundary
<ErrorBoundary fallback={<ErrorFallback />}>
  <Suspense fallback={<Spinner />}>
    <FeatureComponent />
  </Suspense>
</ErrorBoundary>
```

## TypeScript Rules

```ts
// Prefer interfaces for objects, types for unions/intersections
interface User { id: string; email: string; role: 'admin' | 'user' }
type UserOrGuest = User | { role: 'guest' }

// Never use any — use unknown and narrow
const parseData = (raw: unknown): User => {
  if (!isUser(raw)) throw new Error('Invalid user data')
  return raw
}

// Use discriminated unions for state
type RequestState<T> =
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'success'; data: T }
  | { status: 'error'; error: Error }
```

## Performance Rules

- Lazy load ALL routes: `const Dashboard = lazy(() => import('./Dashboard'))`
- Memoize ONLY when you measure a problem: `useMemo`/`useCallback` are not free
- Use `React.memo` for lists of expensive components
- Virtualize long lists: `@tanstack/react-virtual`
- Code-split by feature: each feature chunk loads independently
