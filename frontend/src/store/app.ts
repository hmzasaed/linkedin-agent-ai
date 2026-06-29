/**
 * Store state management using Zustand
 */
import { create } from 'zustand'
import { User, Profile, Post } from '@/types'

interface AppStore {
  user: User | null
  profile: Profile | null
  isLoading: boolean
  error: string | null
  
  setUser: (user: User | null) => void
  setProfile: (profile: Profile | null) => void
  setLoading: (loading: boolean) => void
  setError: (error: string | null) => void
  logout: () => void
}

export const useAppStore = create<AppStore>((set) => ({
  user: null,
  profile: null,
  isLoading: false,
  error: null,
  
  setUser: (user) => set({ user }),
  setProfile: (profile) => set({ profile }),
  setLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
  logout: () => set({ user: null, profile: null }),
}))
