import { Link } from 'react-router-dom'
import { Button, Card, Row, Col } from 'antd'
import { motion } from 'framer-motion'
import { 
  Upload, 
  Zap, 
  Shield, 
  BarChart3, 
  CheckCircle, 
  ArrowRight,
  Sparkles,
  Target,
  Clock
} from 'lucide-react'

const features = [
  {
    icon: <Zap className="w-8 h-8 text-primary-500" />,
    title: 'Lightning Fast',
    description: 'Get validation results in seconds with our optimized YOLOv5 model'
  },
  {
    icon: <Shield className="w-8 h-8 text-success-500" />,
    title: 'Highly Accurate',
    description: 'Advanced object detection with industry-leading accuracy rates'
  },
  {
    icon: <BarChart3 className="w-8 h-8 text-secondary-500" />,
    title: 'Detailed Analytics',
    description: 'Comprehensive insights and performance metrics for your validations'
  }
]

const stats = [
  { number: '99.9%', label: 'Accuracy Rate' },
  { number: '<2s', label: 'Processing Time' },
  { number: '24/7', label: 'Availability' },
  { number: '10MB', label: 'Max File Size' }
]

function HomePage() {
  return (
    <div className="min-h-screen">
      <section className="relative overflow-hidden bg-gradient-to-br from-primary-50 via-white to-secondary-50 py-20">
        <div className="absolute inset-0 bg-grid-pattern opacity-5"></div>
        <div className="relative container mx-auto px-4">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center max-w-4xl mx-auto"
          >
            <div className="flex justify-center mb-6">
              <motion.div
                whileHover={{ scale: 1.1, rotate: 360 }}
                transition={{ duration: 0.5 }}
                className="w-16 h-16 bg-gradient-to-br from-primary-500 to-secondary-500 rounded-2xl flex items-center justify-center shadow-lg"
              >
                <Sparkles className="w-8 h-8 text-white" />
              </motion.div>
            </div>
            
            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6 leading-tight">
              AI-Powered Product
              <span className="bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent">
                {' '}Image Validation
              </span>
            </h1>
            
            <p className="text-xl text-gray-600 mb-8 leading-relaxed max-w-2xl mx-auto">
              Ensure your product images meet platform standards with our advanced YOLOv5 
              object detection system. Fast, accurate, and reliable validation in seconds.
            </p>
            
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link to="/validate">
                <Button 
                  type="primary" 
                  size="large" 
                  icon={<Upload className="w-5 h-5" />}
                  className="h-12 px-8 text-lg font-medium bg-gradient-to-r from-primary-600 to-primary-700 border-none hover:from-primary-700 hover:to-primary-800"
                >
                  Start Validating
                </Button>
              </Link>
              
              <Link to="/dashboard">
                <Button 
                  size="large" 
                  icon={<BarChart3 className="w-5 h-5" />}
                  className="h-12 px-8 text-lg font-medium"
                >
                  View Dashboard
                </Button>
              </Link>
            </div>
          </motion.div>
        </div>
      </section>

      <section className="py-16 bg-white">
        <div className="container mx-auto px-4">
          <Row gutter={[32, 32]} className="mb-16">
            {stats.map((stat, index) => (
              <Col xs={12} md={6} key={index}>
                <motion.div
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                  className="text-center"
                >
                  <div className="text-3xl md:text-4xl font-bold text-primary-600 mb-2">
                    {stat.number}
                  </div>
                  <div className="text-gray-600 font-medium">{stat.label}</div>
                </motion.div>
              </Col>
            ))}
          </Row>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center mb-12"
          >
            <h2 className="text-3xl md:text-4xl font-bold text-gray-900 mb-4">
              Why Choose Our Platform?
            </h2>
            <p className="text-lg text-gray-600 max-w-2xl mx-auto">
              Built with cutting-edge technology to provide the most reliable 
              and efficient image validation solution.
            </p>
          </motion.div>

          <Row gutter={[32, 32]}>
            {features.map((feature, index) => (
              <Col xs={24} md={8} key={index}>
                <motion.div
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                  whileHover={{ y: -5 }}
                >
                  <Card 
                    className="h-full text-center border-0 shadow-medium hover:shadow-strong transition-all duration-300"
                    bodyStyle={{ padding: '2rem' }}
                  >
                    <div className="flex justify-center mb-4">
                      <div className="w-16 h-16 bg-gray-50 rounded-2xl flex items-center justify-center">
                        {feature.icon}
                      </div>
                    </div>
                    <h3 className="text-xl font-semibold text-gray-900 mb-3">
                      {feature.title}
                    </h3>
                    <p className="text-gray-600 leading-relaxed">
                      {feature.description}
                    </p>
                  </Card>
                </motion.div>
              </Col>
            ))}
          </Row>
        </div>
      </section>

      <section className="py-16 bg-gradient-to-br from-primary-600 to-secondary-600 text-white">
        <div className="container mx-auto px-4 text-center">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="max-w-3xl mx-auto"
          >
            <Target className="w-12 h-12 mx-auto mb-6 opacity-90" />
            <h2 className="text-3xl md:text-4xl font-bold mb-6">
              Ready to Validate Your Images?
            </h2>
            <p className="text-xl opacity-90 mb-8 leading-relaxed">
              Join thousands of businesses using our AI-powered validation system 
              to ensure their product images meet the highest standards.
            </p>
            <Link to="/validate">
              <Button 
                size="large" 
                className="h-12 px-8 text-lg font-medium bg-white text-primary-600 border-none hover:bg-gray-50"
                icon={<ArrowRight className="w-5 h-5" />}
              >
                Get Started Now
              </Button>
            </Link>
          </motion.div>
        </div>
      </section>
    </div>
  )
}

export default HomePage
