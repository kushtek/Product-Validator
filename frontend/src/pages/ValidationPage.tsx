import { useState } from 'react'
import { Card, Upload, Button, Progress, Alert, Row, Col, Tag, notification } from 'antd'
import { motion, AnimatePresence } from 'framer-motion'
import { Upload as UploadIcon, CheckCircle, XCircle, Clock, FileImage } from 'lucide-react'
import { validationApi, handleApiError } from '../services/api'
import { ValidationResult, ValidationStatus } from '../types'

const { Dragger } = Upload

function ValidationPage() {
  const [validationStatus, setValidationStatus] = useState<ValidationStatus>('idle')
  const [validationResult, setValidationResult] = useState<ValidationResult | null>(null)
  const [uploadProgress, setUploadProgress] = useState(0)
  const [selectedFile, setSelectedFile] = useState<File | null>(null)

  const handleFileUpload = async (file: File) => {
    setSelectedFile(file)
    setValidationStatus('uploading')
    setUploadProgress(0)
    setValidationResult(null)

    try {
      setValidationStatus('processing')
      setUploadProgress(100)
      
      const result = await validationApi.validateImage(file)
      
      setValidationResult(result)
      setValidationStatus('completed')
      
      if (result.is_valid) {
        notification.success({
          message: 'Success',
          description: 'Image validation passed!',
        })
      } else {
        notification.error({
          message: 'Validation Failed',
          description: 'Image validation failed',
        })
      }
    } catch (error) {
      const errorMessage = handleApiError(error)
      notification.error({
        message: 'Error',
        description: errorMessage,
      })
      setValidationStatus('error')
    }
  }

  const resetValidation = () => {
    setValidationStatus('idle')
    setValidationResult(null)
    setUploadProgress(0)
    setSelectedFile(null)
  }

  const uploadProps = {
    name: 'image',
    multiple: false,
    accept: 'image/*',
    beforeUpload: (file: File) => {
      const isImage = file.type.startsWith('image/')
      if (!isImage) {
        notification.error({
          message: 'Invalid File',
          description: 'Please upload an image file',
        })
        return false
      }
      
      const isLt10M = file.size / 1024 / 1024 < 10
      if (!isLt10M) {
        notification.error({
          message: 'File Too Large',
          description: 'Image must be smaller than 10MB',
        })
        return false
      }
      
      handleFileUpload(file)
      return false
    },
    showUploadList: false,
  }

  return (
    <div className="max-w-4xl mx-auto">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <div className="text-center mb-8">
          <h1 className="text-3xl md:text-4xl font-bold text-gray-900 mb-4">
            Image Validation
          </h1>
          <p className="text-lg text-gray-600 max-w-2xl mx-auto">
            Upload your product image to validate it against our quality standards using AI-powered object detection.
          </p>
        </div>

        <Card className="mb-8 border-0 shadow-medium">
          <Dragger {...uploadProps} className="border-2 border-dashed border-gray-300 hover:border-primary-400 transition-colors">
            <div className="py-12">
              <div className="flex justify-center mb-4">
                <div className="w-16 h-16 bg-primary-50 rounded-full flex items-center justify-center">
                  <UploadIcon className="w-8 h-8 text-primary-500" />
                </div>
              </div>
              <p className="text-xl font-medium text-gray-700 mb-2">
                Click or drag image to upload
              </p>
              <p className="text-gray-500">
                Supports JPEG, PNG, WEBP up to 10MB
              </p>
            </div>
          </Dragger>
        </Card>

        <AnimatePresence>
          {validationStatus !== 'idle' && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.3 }}
            >
              <Card className="mb-8 border-0 shadow-medium">
                <div className="text-center">
                  {validationStatus === 'uploading' && (
                    <div>
                      <Clock className="w-12 h-12 text-primary-500 mx-auto mb-4" />
                      <h3 className="text-lg font-medium mb-4">Uploading Image...</h3>
                      <Progress percent={uploadProgress} status="active" />
                    </div>
                  )}

                  {validationStatus === 'processing' && (
                    <div>
                      <motion.div
                        animate={{ rotate: 360 }}
                        transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                        className="w-12 h-12 mx-auto mb-4"
                      >
                        <FileImage className="w-12 h-12 text-primary-500" />
                      </motion.div>
                      <h3 className="text-lg font-medium mb-2">Processing Image...</h3>
                      <p className="text-gray-600">AI is analyzing your image</p>
                    </div>
                  )}

                  {validationStatus === 'error' && (
                    <div>
                      <XCircle className="w-12 h-12 text-danger-500 mx-auto mb-4" />
                      <h3 className="text-lg font-medium text-danger-600 mb-4">
                        Validation Failed
                      </h3>
                      <Button onClick={resetValidation}>Try Again</Button>
                    </div>
                  )}
                </div>
              </Card>
            </motion.div>
          )}
        </AnimatePresence>

        <AnimatePresence>
          {validationResult && validationStatus === 'completed' && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5 }}
            >
              <Card className="border-0 shadow-medium">
                <div className="text-center mb-6">
                  {validationResult.is_valid ? (
                    <CheckCircle className="w-16 h-16 text-success-500 mx-auto mb-4" />
                  ) : (
                    <XCircle className="w-16 h-16 text-danger-500 mx-auto mb-4" />
                  )}
                  
                  <Alert
                    message={validationResult.is_valid ? 'Validation Passed' : 'Validation Failed'}
                    description={validationResult.message}
                    type={validationResult.is_valid ? 'success' : 'error'}
                    showIcon
                    className="mb-6"
                  />
                </div>

                <Row gutter={[24, 24]}>
                  <Col xs={24} md={12}>
                    <Card size="small" title="Detected Objects" className="h-full">
                      <div className="space-y-2">
                        {validationResult.detected_objects.map((obj, index) => (
                          <Tag key={index} color="blue" className="mb-2">
                            {obj}
                          </Tag>
                        ))}
                        {validationResult.detected_objects.length === 0 && (
                          <p className="text-gray-500">No objects detected</p>
                        )}
                      </div>
                    </Card>
                  </Col>

                  <Col xs={24} md={12}>
                    <Card size="small" title="Validation Details" className="h-full">
                      <div className="space-y-3">
                        <div className="flex justify-between">
                          <span className="text-gray-600">Total Detections:</span>
                          <span className="font-medium">{validationResult.total_detections}</span>
                        </div>
                        <div className="flex justify-between">
                          <span className="text-gray-600">Processing Time:</span>
                          <span className="font-medium">{validationResult.processing_time}s</span>
                        </div>
                        {validationResult.errors.length > 0 && (
                          <div>
                            <span className="text-gray-600">Issues Found:</span>
                            <div className="mt-2">
                              {validationResult.errors.map((error, index) => (
                                <Tag key={index} color="red" className="mb-1">
                                  {error}
                                </Tag>
                              ))}
                            </div>
                          </div>
                        )}
                      </div>
                    </Card>
                  </Col>
                </Row>

                <div className="text-center mt-6">
                  <Button size="large" onClick={resetValidation}>
                    Validate Another Image
                  </Button>
                </div>
              </Card>
            </motion.div>
          )}
        </AnimatePresence>
      </motion.div>
    </div>
  )
}

export default ValidationPage
