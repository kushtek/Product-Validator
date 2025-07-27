import { useState, useEffect } from 'react'
import { Card, Row, Col, Statistic, Badge, Alert } from 'antd'
import { motion } from 'framer-motion'
import { CheckCircle, XCircle, Clock, Activity, TrendingUp, Server } from 'lucide-react'
import { healthApi, handleApiError } from '../services/api'
import { HealthStatus } from '../types'
import toast from 'react-hot-toast'

function DashboardPage() {
  const [healthStatus, setHealthStatus] = useState<HealthStatus | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    checkSystemHealth()
  }, [])

  const checkSystemHealth = async () => {
    try {
      setLoading(true)
      const health = await healthApi.checkHealth()
      setHealthStatus(health)
    } catch (error) {
      const errorMessage = handleApiError(error)
      toast.error(errorMessage)
    } finally {
      setLoading(false)
    }
  }

  const mockStats = {
    totalValidations: 1247,
    successfulValidations: 1089,
    failedValidations: 158,
    averageProcessingTime: 1.8,
    systemUptime: '99.9%',
    todayValidations: 45
  }

  const successRate = ((mockStats.successfulValidations / mockStats.totalValidations) * 100).toFixed(1)

  return (
    <div>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <div className="mb-8">
          <h1 className="text-3xl md:text-4xl font-bold text-gray-900 mb-4">
            System Dashboard
          </h1>
          <p className="text-lg text-gray-600">
            Monitor your image validation system performance and health metrics.
          </p>
        </div>

        <Row gutter={[24, 24]} className="mb-8">
          <Col xs={24} sm={12} lg={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.1 }}
            >
              <Card className="border-0 shadow-medium">
                <Statistic
                  title="Total Validations"
                  value={mockStats.totalValidations}
                  prefix={<Activity className="w-5 h-5 text-primary-500" />}
                  valueStyle={{ color: '#3b82f6' }}
                />
              </Card>
            </motion.div>
          </Col>

          <Col xs={24} sm={12} lg={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.2 }}
            >
              <Card className="border-0 shadow-medium">
                <Statistic
                  title="Success Rate"
                  value={successRate}
                  suffix="%"
                  prefix={<CheckCircle className="w-5 h-5 text-success-500" />}
                  valueStyle={{ color: '#22c55e' }}
                />
              </Card>
            </motion.div>
          </Col>

          <Col xs={24} sm={12} lg={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.3 }}
            >
              <Card className="border-0 shadow-medium">
                <Statistic
                  title="Avg Processing Time"
                  value={mockStats.averageProcessingTime}
                  suffix="s"
                  prefix={<Clock className="w-5 h-5 text-warning-500" />}
                  valueStyle={{ color: '#f59e0b' }}
                />
              </Card>
            </motion.div>
          </Col>

          <Col xs={24} sm={12} lg={6}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.4 }}
            >
              <Card className="border-0 shadow-medium">
                <Statistic
                  title="System Uptime"
                  value={mockStats.systemUptime}
                  prefix={<TrendingUp className="w-5 h-5 text-secondary-500" />}
                  valueStyle={{ color: '#a855f7' }}
                />
              </Card>
            </motion.div>
          </Col>
        </Row>

        <Row gutter={[24, 24]}>
          <Col xs={24} lg={12}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.5 }}
            >
              <Card 
                title="System Health" 
                className="border-0 shadow-medium h-full"
                extra={
                  <Badge 
                    status={healthStatus?.status === 'healthy' ? 'success' : 'error'} 
                    text={healthStatus?.status === 'healthy' ? 'Online' : 'Offline'} 
                  />
                }
              >
                {loading ? (
                  <div className="text-center py-8">
                    <Clock className="w-8 h-8 text-gray-400 mx-auto mb-2" />
                    <p className="text-gray-500">Checking system health...</p>
                  </div>
                ) : healthStatus ? (
                  <div className="space-y-4">
                    <Alert
                      message="System Status"
                      description={`${healthStatus.service} is running normally`}
                      type="success"
                      showIcon
                      icon={<Server className="w-4 h-4" />}
                    />
                    <div className="grid grid-cols-1 gap-3">
                      <div className="flex justify-between items-center p-3 bg-gray-50 rounded-lg">
                        <span className="text-gray-600">Service Version</span>
                        <span className="font-medium">{healthStatus.version}</span>
                      </div>
                      <div className="flex justify-between items-center p-3 bg-gray-50 rounded-lg">
                        <span className="text-gray-600">API Endpoints</span>
                        <span className="font-medium text-success-600">Active</span>
                      </div>
                    </div>
                  </div>
                ) : (
                  <Alert
                    message="System Offline"
                    description="Unable to connect to the validation service"
                    type="error"
                    showIcon
                  />
                )}
              </Card>
            </motion.div>
          </Col>

          <Col xs={24} lg={12}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.6 }}
            >
              <Card title="Recent Activity" className="border-0 shadow-medium h-full">
                <div className="space-y-4">
                  <div className="flex items-center space-x-3 p-3 bg-success-50 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-success-500" />
                    <div className="flex-1">
                      <p className="font-medium text-gray-900">Validation Completed</p>
                      <p className="text-sm text-gray-500">Product image validated successfully</p>
                    </div>
                    <span className="text-xs text-gray-400">2 min ago</span>
                  </div>

                  <div className="flex items-center space-x-3 p-3 bg-danger-50 rounded-lg">
                    <XCircle className="w-5 h-5 text-danger-500" />
                    <div className="flex-1">
                      <p className="font-medium text-gray-900">Validation Failed</p>
                      <p className="text-sm text-gray-500">Prohibited object detected: person</p>
                    </div>
                    <span className="text-xs text-gray-400">5 min ago</span>
                  </div>

                  <div className="flex items-center space-x-3 p-3 bg-primary-50 rounded-lg">
                    <Activity className="w-5 h-5 text-primary-500" />
                    <div className="flex-1">
                      <p className="font-medium text-gray-900">System Health Check</p>
                      <p className="text-sm text-gray-500">All systems operational</p>
                    </div>
                    <span className="text-xs text-gray-400">10 min ago</span>
                  </div>
                </div>
              </Card>
            </motion.div>
          </Col>
        </Row>
      </motion.div>
    </div>
  )
}

export default DashboardPage
