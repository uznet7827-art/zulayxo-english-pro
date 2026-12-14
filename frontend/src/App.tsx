import React from "react";
import { AuthModal } from "./components/AuthModal";
import { CommandSearch } from "./components/CommandSearch";
import { Layout } from "./components/Layout";
import { AppProvider, useApp } from "./context/AppContext";
import { AdminApp } from "./miniapp/AdminApp";
import { MiniApp } from "./miniapp/MiniApp";
import { AdminPage } from "./pages/AdminPage";
import { CoursesPage } from "./pages/CoursesPage";
import { DashboardPage } from "./pages/DashboardPage";
import { MockExamsPage } from "./pages/MockExamsPage";
import { ProfilePage } from "./pages/ProfilePage";
import { UnitDetailPage } from "./pages/UnitDetailPage";

const AppContent: React.FC = () => {
  const { route } = useApp();
  if (window.location.pathname.startsWith("/admin-app")) {
    return <AdminApp />;
  }
  const isMiniApp =
    window.location.pathname.startsWith("/miniapp") ||
    new URLSearchParams(window.location.search).get("miniapp") === "1";

  if (isMiniApp) {
    return <MiniApp />;
  }

  return (
    <Layout>
      {route.page === "dashboard" && <DashboardPage />}
      {route.page === "courses" && <CoursesPage initialCourseId={route.courseId} />}
      {route.page === "unit" && <UnitDetailPage unitId={route.unitId} />}
      {route.page === "mocks" && <MockExamsPage initialMockId={route.mockId} />}
      {route.page === "profile" && <ProfilePage />}
      {route.page === "admin" && <AdminPage />}
      <CommandSearch />
      <AuthModal />
    </Layout>
  );
};

export default function App() {
  return (
    <AppProvider>
      <AppContent />
    </AppProvider>
  );
}
