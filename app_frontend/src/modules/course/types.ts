export interface ExerciseListItem {
  slug: string
  title: string
  stars: number
  best_cpm: number | null
}

export interface Section {
  slug: string
  title: string
  description: string
  exercises: ExerciseListItem[]
}

export interface Module {
  slug: string
  title: string
  subtitle: string
  description: string
  target_cpm: number
  sections: Section[]
}
