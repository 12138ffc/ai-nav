export type ProviderStatus = "free" | "freemium" | "paid" | "api"

export interface AIModel {
  id: string
  name: string
  company: string
  url: string
  description: string
  tags: string[]
  category: string
  status: ProviderStatus
  isNew?: boolean
  isHot?: boolean
  isFree?: boolean
  note?: string
}

export interface Category {
  id: string
  name: string
  emoji: string
  description: string
}
