import { ReactNode } from 'react'
import { Layout as AntLayout } from 'antd'
import Header from './Header'
import Footer from './Footer'

const { Content } = AntLayout

interface LayoutProps {
  children: ReactNode
}

function Layout({ children }: LayoutProps) {
  return (
    <AntLayout className="min-h-screen bg-gray-50">
      <Header />
      <Content className="flex-1">
        <main className="container mx-auto px-4 py-8">
          {children}
        </main>
      </Content>
      <Footer />
    </AntLayout>
  )
}

export default Layout
