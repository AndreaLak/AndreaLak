import { createRoot } from 'react-dom/client'
import { MotionConfig } from 'framer-motion'
import SceneOverview from '@/components/landing/scenes/SceneOverview'
import SceneDetection from '@/components/landing/scenes/SceneDetection'
import SceneAIAssistant from '@/components/landing/scenes/SceneAIAssistant'
import ScenePlaylists from '@/components/landing/scenes/ScenePlaylists'
import SceneIdentityAnalytics from '@/components/landing/scenes/SceneIdentityAnalytics'

const SCENES: Record<string, () => JSX.Element> = {
  overview: SceneOverview,
  tagging: SceneDetection,
  pepito: SceneAIAssistant,
  playlists: ScenePlaylists,
  analytics: SceneIdentityAnalytics,
}

// Renders a live landing-page scene into el; returns a cleanup function.
export function mount(el: HTMLElement, id: string) {
  const Scene = SCENES[id]
  const root = createRoot(el)
  root.render(<MotionConfig reducedMotion="user"><Scene /></MotionConfig>)
  return () => root.unmount()
}
