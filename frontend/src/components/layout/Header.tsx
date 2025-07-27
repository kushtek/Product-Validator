import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'
import { Layout, Menu, Button, Drawer } from 'antd'
import { motion } from 'framer-motion'
import { Menu as MenuIcon, X, Zap, BarChart3, History, Upload } from 'lucide-react'

const { Header: AntHeader } = Layout

const menuItems = [
  { key: '/', label: 'Home', icon: <Zap size={18} /> },
  { key: '/validate', label: 'Validate', icon: <Upload size={18} /> },
  { key: '/dashboard', label: 'Dashboard', icon: <BarChart3 size={18} /> },
  { key: '/history', label: 'History', icon: <History size={18} /> },
]

function Header() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)
  const location = useLocation()

  const toggleMobileMenu = () => {
    setMobileMenuOpen(!mobileMenuOpen)
  }

  return (
    <AntHeader className="bg-white shadow-sm border-b border-gray-100 px-4 h-16 flex items-center justify-between">
      <div className="flex items-center">
        <Link to="/" className="flex items-center space-x-2 text-xl font-bold text-primary-600 hover:text-primary-700 transition-colors">
          <motion.div
            whileHover={{ rotate: 360 }}
            transition={{ duration: 0.5 }}
            className="w-8 h-8 bg-gradient-to-br from-primary-500 to-secondary-500 rounded-lg flex items-center justify-center"
          >
            <Zap size={20} className="text-white" />
          </motion.div>
          <span>ProductValidator</span>
        </Link>
      </div>

      <nav className="hidden md:block">
        <Menu
          mode="horizontal"
          selectedKeys={[location.pathname]}
          className="border-none bg-transparent"
          items={menuItems.map(item => ({
            key: item.key,
            label: (
              <Link to={item.key} className="flex items-center space-x-2">
                {item.icon}
                <span>{item.label}</span>
              </Link>
            ),
          }))}
        />
      </nav>

      <Button
        type="text"
        icon={<MenuIcon size={20} />}
        onClick={toggleMobileMenu}
        className="md:hidden"
      />

      <Drawer
        title="Navigation"
        placement="right"
        onClose={toggleMobileMenu}
        open={mobileMenuOpen}
        className="md:hidden"
      >
        <div className="space-y-4">
          {menuItems.map(item => (
            <Link
              key={item.key}
              to={item.key}
              onClick={toggleMobileMenu}
              className={`flex items-center space-x-3 p-3 rounded-lg transition-colors ${
                location.pathname === item.key
                  ? 'bg-primary-50 text-primary-600'
                  : 'hover:bg-gray-50'
              }`}
            >
              {item.icon}
              <span className="font-medium">{item.label}</span>
            </Link>
          ))}
        </div>
      </Drawer>
    </AntHeader>
  )
}

export default Header
