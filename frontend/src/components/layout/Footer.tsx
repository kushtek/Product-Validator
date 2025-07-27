import { Layout } from 'antd'
import { Heart, Github, Linkedin } from 'lucide-react'

const { Footer: AntFooter } = Layout

function Footer() {
  const currentYear = new Date().getFullYear()

  return (
    <AntFooter className="bg-gray-900 text-gray-300 py-8">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div>
            <h3 className="text-white font-semibold mb-4">Product Validator</h3>
            <p className="text-sm text-gray-400 leading-relaxed">
              AI-powered product image validation system using YOLOv5 object detection.
              Ensure your product images meet platform standards with advanced machine learning.
            </p>
          </div>
          
          <div>
            <h3 className="text-white font-semibold mb-4">Features</h3>
            <ul className="space-y-2 text-sm text-gray-400">
              <li>Real-time image validation</li>
              <li>YOLOv5 object detection</li>
              <li>Professional dashboard</li>
              <li>Validation history</li>
              <li>Performance analytics</li>
            </ul>
          </div>
          
          <div>
            <h3 className="text-white font-semibold mb-4">Technology</h3>
            <ul className="space-y-2 text-sm text-gray-400">
              <li>React + TypeScript</li>
              <li>Django REST Framework</li>
              <li>YOLOv5 Machine Learning</li>
              <li>Tailwind CSS</li>
              <li>Framer Motion</li>
            </ul>
          </div>
        </div>
        
        <div className="border-t border-gray-800 mt-8 pt-8 flex flex-col md:flex-row justify-between items-center">
          <div className="flex items-center space-x-1 text-sm text-gray-400">
            <span>Made with</span>
            <Heart size={16} className="text-red-500 fill-current" />
            <span>for better product validation</span>
          </div>
          
          <div className="flex items-center space-x-4 mt-4 md:mt-0">
            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              className="text-gray-400 hover:text-white transition-colors"
            >
              <Github size={20} />
            </a>
            <a
              href="https://linkedin.com"
              target="_blank"
              rel="noopener noreferrer"
              className="text-gray-400 hover:text-white transition-colors"
            >
              <Linkedin size={20} />
            </a>
          </div>
        </div>
        
        <div className="text-center mt-4 text-sm text-gray-500">
          © {currentYear} Product Validator. All rights reserved.
        </div>
      </div>
    </AntFooter>
  )
}

export default Footer
