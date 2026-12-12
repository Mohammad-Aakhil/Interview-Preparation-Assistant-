import { Outlet } from 'react-router-dom'
import Sidebar from './Sidebar'
import TopBar from './TopBar'

export default function Layout() {
  return (
    <>
      <Sidebar />
      <main className="ml-64 min-h-screen">
        <TopBar />
        <Outlet />
      </main>
    </>
  )
}
