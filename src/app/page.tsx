"use client"

import { useState, useMemo } from "react"
import Link from "next/link"
import { ExternalLink, Search, ChevronDown, Sparkles } from "lucide-react"
import { CATEGORIES, MODELS, ALL_TAGS } from "@/lib/data"
import type { AIModel } from "@/lib/types"

export default function HomePage() {
  const [search, setSearch] = useState("")
  const [activeCategory, setActiveCategory] = useState<string>("all")

  const filtered = useMemo(() => {
    return MODELS.filter(m => {
      if (activeCategory !== "all" && m.category !== activeCategory) return false
      if (search) {
        const q = search.toLowerCase()
        return (
          m.name.toLowerCase().includes(q) ||
          m.company.toLowerCase().includes(q) ||
          m.description.toLowerCase().includes(q) ||
          m.tags.some(t => t.toLowerCase().includes(q))
        )
      }
      return true
    })
  }, [search, activeCategory])

  const hotModels = MODELS.filter(m => m.isHot)
  const newModels = MODELS.filter(m => m.isNew)
  const freeModels = MODELS.filter(m => m.isFree)

  return (
    <div>
      {/* Hero */}
      <section className="relative overflow-hidden border-b border-border/60 bg-gradient-to-br from-primary/5 via-background to-accent/5">
        <div className="relative mx-auto max-w-5xl px-4 sm:px-6 py-16 sm:py-20 text-center">
          <div className="inline-flex items-center gap-2 px-3 py-1.5 bg-primary/10 text-primary text-xs font-medium rounded-full mb-6">
            <Sparkles className="h-3.5 w-3.5" />
            已收录 {MODELS.length}+ 款 AI 大模型
          </div>
          <h1 className="text-3xl sm:text-5xl font-bold leading-tight mb-4 tracking-tight">
            全球 AI 大模型<span className="text-primary">导航</span>
          </h1>
          <p className="text-muted-foreground text-base sm:text-lg max-w-xl mx-auto mb-8">
            搜 AI 工具、找大模型官网入口、看最新模型动态 —— <br className="hidden sm:block" />
            这一个就够了
          </p>
          {/* Search */}
          <div className="relative max-w-lg mx-auto">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
            <input
              type="text"
              value={search}
              onChange={e => setSearch(e.target.value)}
              placeholder="搜索 AI 大模型名称、公司、功能..."
              className="w-full pl-11 pr-4 py-3 bg-background border border-input rounded-2xl text-sm focus:outline-none focus:ring-2 focus:ring-ring/30 shadow-sm transition-all"
            />
          </div>
        </div>
      </section>

      {/* Quick picks: Hot + New + Free */}
      <section className="mx-auto max-w-7xl px-4 sm:px-6 -mt-4">
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
          <QuickCard title="🔥 热门模型" models={hotModels} />
          <QuickCard title="🆕 最新上线" models={newModels} />
          <QuickCard title="🆓 免费可用" models={freeModels} />
        </div>
      </section>

      {/* Category tabs */}
      <section className="mx-auto max-w-7xl px-4 sm:px-6 py-10">
        <div className="flex flex-wrap gap-2 mb-8">
          <button
            onClick={() => setActiveCategory("all")}
            className={`px-4 py-2 text-sm font-medium rounded-full border transition-all ${
              activeCategory === "all"
                ? "bg-primary text-primary-foreground border-primary shadow-sm"
                : "bg-card border-border text-muted-foreground hover:text-foreground hover:border-primary/40"
            }`}
          >
            全部 ({MODELS.length})
          </button>
          {CATEGORIES.map(cat => (
            <button
              key={cat.id}
              onClick={() => setActiveCategory(cat.id)}
              className={`px-4 py-2 text-sm rounded-full border transition-all ${
                activeCategory === cat.id
                  ? "bg-primary text-primary-foreground border-primary shadow-sm"
                  : "bg-card border-border text-muted-foreground hover:text-foreground hover:border-primary/40"
              }`}
            >
              {cat.emoji} {cat.name} ({MODELS.filter(m => m.category === cat.id).length})
            </button>
          ))}
        </div>

        {/* Result count */}
        <div className="mb-4 text-sm text-muted-foreground">
          共 <span className="font-medium text-foreground">{filtered.length}</span> 个 AI 模型
        </div>

        {/* Model grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {filtered.map((model, idx) => (
            <ModelCard key={model.id} model={model} index={idx} />
          ))}
        </div>

        {filtered.length === 0 && (
          <div className="text-center py-20">
            <span className="text-5xl block mb-4 opacity-30">🤖</span>
            <p className="text-muted-foreground">没有找到匹配的 AI 模型</p>
          </div>
        )}
      </section>

      {/* Footer note */}
      <section className="text-center py-12 text-xs text-muted-foreground border-t border-border/60">
        <p>收录全球 AI 大模型官网入口，持续更新中</p>
        <p className="mt-1">如有遗漏或链接失效，欢迎反馈</p>
      </section>
    </div>
  )
}

function QuickCard({ title, models }: { title: string; models: AIModel[] }) {
  return (
    <div className="p-4 bg-card border border-border/60 rounded-xl">
      <h3 className="text-sm font-medium mb-3">{title}</h3>
      <div className="space-y-1.5">
        {models.slice(0, 5).map(m => (
          <a
            key={m.id}
            href={m.url}
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center justify-between group p-2 -mx-2 rounded-lg hover:bg-muted/50 transition-all"
          >
            <span className="text-sm">{m.name}</span>
            <span className="text-[11px] text-muted-foreground group-hover:text-primary transition-colors">{m.company}</span>
          </a>
        ))}
        {models.length > 5 && (
          <p className="text-xs text-muted-foreground text-center pt-1">+{models.length - 5} 更多</p>
        )}
      </div>
    </div>
  )
}

function ModelCard({ model, index }: { model: AIModel; index: number }) {
  return (
    <a
      href={model.url}
      target="_blank"
      rel="noopener noreferrer"
      className="group block bg-card border border-border/60 rounded-xl p-4 hover:border-primary/40 hover:shadow-sm transition-all animate-fade-in"
      style={{ animationDelay: `${(index % 12) * 50}ms` }}
    >
      <div className="flex items-start justify-between gap-3 mb-2">
        <div className="min-w-0">
          <h3 className="font-medium text-sm group-hover:text-primary transition-colors truncate">
            {model.name}
          </h3>
          <p className="text-xs text-muted-foreground truncate">{model.company}</p>
        </div>
        <div className="flex items-center gap-1 shrink-0">
          {model.isNew && <span className="px-1.5 py-0.5 bg-blue-500/10 text-blue-600 text-[10px] font-medium rounded">NEW</span>}
          {model.isFree && <span className="px-1.5 py-0.5 bg-green-500/10 text-green-600 text-[10px] font-medium rounded">FREE</span>}
          {model.isHot && <span className="px-1.5 py-0.5 bg-red-500/10 text-red-600 text-[10px] font-medium rounded">HOT</span>}
          <ExternalLink className="h-3.5 w-3.5 text-muted-foreground opacity-0 group-hover:opacity-100 transition-all" />
        </div>
      </div>
      <p className="text-xs text-muted-foreground leading-relaxed line-clamp-2 mb-3">
        {model.description}
      </p>
      <div className="flex flex-wrap gap-1">
        {model.tags.slice(0, 3).map(tag => (
          <span key={tag} className="px-1.5 py-0.5 bg-muted text-[10px] text-muted-foreground rounded">
            {tag}
          </span>
        ))}
      </div>
    </a>
  )
}
