export interface ValidationResult {
  is_valid: boolean
  detected_objects: string[]
  errors: string[]
  confidence_scores: Record<string, number>
  total_detections: number
  message: string
  processing_time: number
}

export interface ApiResponse<T = any> {
  data?: T
  error?: string
  message?: string
}

export interface HealthStatus {
  status: string
  service: string
  version: string
  endpoints: {
    validation: string
    health: string
  }
}

export interface ValidationRequest {
  id: string
  original_filename: string
  file_size: number
  file_format: string
  is_valid: boolean
  detected_objects: string[]
  prohibited_objects: string[]
  confidence_scores: Record<string, number>
  processing_time: number
  status: 'pending' | 'processing' | 'completed' | 'failed'
  created_at: string
  updated_at: string
}

export interface SystemMetrics {
  date: string
  total_requests: number
  successful_validations: number
  failed_validations: number
  average_processing_time: number
  valid_images: number
  invalid_images: number
  success_rate: number
  validation_rate: number
}

export interface ValidationRule {
  id: number
  name: string
  object_name: string
  is_prohibited: boolean
  confidence_threshold: number
  description: string
  is_active: boolean
  created_at: string
}

export interface UploadProgress {
  loaded: number
  total: number
  percentage: number
}

export interface Theme {
  isDark: boolean
  toggle: () => void
}

export type ValidationStatus = 'idle' | 'uploading' | 'processing' | 'completed' | 'error'

export interface ImageFile {
  file: File
  preview: string
  name: string
  size: number
  type: string
}
