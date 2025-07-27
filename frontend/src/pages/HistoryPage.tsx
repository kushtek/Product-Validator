import { Card, Table, Tag, Button, Empty } from 'antd'
import { motion } from 'framer-motion'
import { CheckCircle, XCircle, Clock, FileImage, Calendar } from 'lucide-react'

const mockHistoryData = [
  {
    id: '1',
    filename: 'product-shoe-001.jpg',
    timestamp: '2025-01-27 10:30:15',
    status: 'completed',
    isValid: true,
    detectedObjects: ['shoe', 'laces'],
    processingTime: 1.2,
    errors: []
  },
  {
    id: '2',
    filename: 'product-bag-002.jpg',
    timestamp: '2025-01-27 10:25:42',
    status: 'completed',
    isValid: false,
    detectedObjects: ['handbag', 'person'],
    processingTime: 1.8,
    errors: ['person']
  },
  {
    id: '3',
    filename: 'product-watch-003.jpg',
    timestamp: '2025-01-27 10:20:18',
    status: 'completed',
    isValid: true,
    detectedObjects: ['watch'],
    processingTime: 0.9,
    errors: []
  },
  {
    id: '4',
    filename: 'product-phone-004.jpg',
    timestamp: '2025-01-27 10:15:33',
    status: 'completed',
    isValid: false,
    detectedObjects: ['cell phone', 'person', 'car'],
    processingTime: 2.1,
    errors: ['person', 'car']
  },
  {
    id: '5',
    filename: 'product-laptop-005.jpg',
    timestamp: '2025-01-27 10:10:07',
    status: 'completed',
    isValid: true,
    detectedObjects: ['laptop'],
    processingTime: 1.5,
    errors: []
  }
]

function HistoryPage() {
  const columns = [
    {
      title: 'Image',
      dataIndex: 'filename',
      key: 'filename',
      render: (filename: string) => (
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 bg-gray-100 rounded-lg flex items-center justify-center">
            <FileImage className="w-5 h-5 text-gray-500" />
          </div>
          <div>
            <p className="font-medium text-gray-900">{filename}</p>
          </div>
        </div>
      ),
    },
    {
      title: 'Status',
      dataIndex: 'isValid',
      key: 'status',
      render: (isValid: boolean) => (
        <div className="flex items-center space-x-2">
          {isValid ? (
            <>
              <CheckCircle className="w-4 h-4 text-success-500" />
              <Tag color="success">Valid</Tag>
            </>
          ) : (
            <>
              <XCircle className="w-4 h-4 text-danger-500" />
              <Tag color="error">Invalid</Tag>
            </>
          )}
        </div>
      ),
    },
    {
      title: 'Detected Objects',
      dataIndex: 'detectedObjects',
      key: 'detectedObjects',
      render: (objects: string[]) => (
        <div className="space-x-1">
          {objects.slice(0, 3).map((obj, index) => (
            <Tag key={index} color="blue" className="mb-1">
              {obj}
            </Tag>
          ))}
          {objects.length > 3 && (
            <Tag color="default">+{objects.length - 3} more</Tag>
          )}
        </div>
      ),
    },
    {
      title: 'Processing Time',
      dataIndex: 'processingTime',
      key: 'processingTime',
      render: (time: number) => (
        <div className="flex items-center space-x-1">
          <Clock className="w-4 h-4 text-gray-400" />
          <span className="text-gray-600">{time}s</span>
        </div>
      ),
    },
    {
      title: 'Timestamp',
      dataIndex: 'timestamp',
      key: 'timestamp',
      render: (timestamp: string) => (
        <div className="flex items-center space-x-1">
          <Calendar className="w-4 h-4 text-gray-400" />
          <span className="text-gray-600 text-sm">{timestamp}</span>
        </div>
      ),
    },
    {
      title: 'Issues',
      dataIndex: 'errors',
      key: 'errors',
      render: (errors: string[]) => (
        <div>
          {errors.length > 0 ? (
            <div className="space-x-1">
              {errors.map((error, index) => (
                <Tag key={index} color="red" className="mb-1">
                  {error}
                </Tag>
              ))}
            </div>
          ) : (
            <Tag color="success">None</Tag>
          )}
        </div>
      ),
    },
  ]

  return (
    <div>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <div className="mb-8">
          <h1 className="text-3xl md:text-4xl font-bold text-gray-900 mb-4">
            Validation History
          </h1>
          <p className="text-lg text-gray-600">
            Review your previous image validation results and performance metrics.
          </p>
        </div>

        <Card className="border-0 shadow-medium">
          <div className="mb-6 flex flex-col sm:flex-row justify-between items-start sm:items-center space-y-4 sm:space-y-0">
            <div>
              <h3 className="text-lg font-semibold text-gray-900">Recent Validations</h3>
              <p className="text-gray-600">Last 5 validation requests</p>
            </div>
            <Button type="primary" className="bg-primary-600 hover:bg-primary-700">
              Export History
            </Button>
          </div>

          {mockHistoryData.length > 0 ? (
            <Table
              columns={columns}
              dataSource={mockHistoryData}
              rowKey="id"
              pagination={{
                pageSize: 10,
                showSizeChanger: true,
                showQuickJumper: true,
                showTotal: (total, range) =>
                  `${range[0]}-${range[1]} of ${total} validations`,
              }}
              className="border-0"
            />
          ) : (
            <Empty
              image={Empty.PRESENTED_IMAGE_SIMPLE}
              description={
                <div className="text-center">
                  <p className="text-gray-500 mb-4">No validation history found</p>
                  <Button type="primary" href="/validate">
                    Start Validating Images
                  </Button>
                </div>
              }
            />
          )}
        </Card>

        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-6">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
          >
            <Card className="border-0 shadow-medium text-center">
              <div className="text-2xl font-bold text-primary-600 mb-2">
                {mockHistoryData.length}
              </div>
              <div className="text-gray-600">Total Validations</div>
            </Card>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.3 }}
          >
            <Card className="border-0 shadow-medium text-center">
              <div className="text-2xl font-bold text-success-600 mb-2">
                {mockHistoryData.filter(item => item.isValid).length}
              </div>
              <div className="text-gray-600">Successful</div>
            </Card>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.4 }}
          >
            <Card className="border-0 shadow-medium text-center">
              <div className="text-2xl font-bold text-warning-600 mb-2">
                {(mockHistoryData.reduce((sum, item) => sum + item.processingTime, 0) / mockHistoryData.length).toFixed(1)}s
              </div>
              <div className="text-gray-600">Avg Processing Time</div>
            </Card>
          </motion.div>
        </div>
      </motion.div>
    </div>
  )
}

export default HistoryPage
