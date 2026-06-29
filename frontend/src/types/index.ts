/**
 * LinkedMind AI Types
 */

export interface User {
  id: string
  email: string
  linkedin_id: string
  first_name: string
  last_name: string
  profile_picture_url?: string
  created_at: string
}

export interface Profile {
  id: string
  headline?: string
  about?: string
  location?: string
  industry?: string
  followers_count: number
  connections_count: number
  writing_style?: Record<string, unknown>
  professional_tone?: string
  interests?: string[]
  goals?: string[]
}

export interface Post {
  id: string
  content: string
  content_type: string
  hashtags: string[]
  status: 'draft' | 'scheduled' | 'published' | 'failed'
  impressions: number
  likes: number
  comments_count: number
  scheduled_at?: string
  published_at?: string
  created_at: string
}

export interface Comment {
  id: string
  comment_text: string
  comment_type: string
  post_url: string
  post_author: string
  status: 'draft' | 'posted' | 'failed'
  created_at: string
}

export interface Message {
  id: string
  content: string
  message_type: string
  recipient_name: string
  status: 'draft' | 'sent' | 'failed'
  created_at: string
}

export interface Analytics {
  id: string
  date: string
  followers_count: number
  engagement_rate: number
  impressions: number
  likes: number
  comments_count: number
  shares: number
}

export interface ContentGenerationRequest {
  content_type: string
  topic?: string
  tone?: string
  length?: string
  hashtags?: boolean
  with_call_to_action?: boolean
}

export interface TokenResponse {
  access_token: string
  token_type: string
  expires_in: number
}
