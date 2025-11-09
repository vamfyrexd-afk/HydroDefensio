import { Outlet } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useAppDispatch, useAppSelector } from '@/app/hooks';
import { logout } from '@/features/auth/authSlice';
import { setTheme, setLanguage } from '@/features/settings/settingsSlice';

function App() {
  const { t, i18n } = useTranslation();
  const dispatch = useAppDispatch();
  const { user, token } = useAppSelector((state) => state.auth);
  const { theme, language } = useAppSelector((state) => state.settings);

  const handleThemeToggle = () => {
    dispatch(setTheme(theme === 'light' ? 'dark' : 'light'));
  };

  const handleLanguageChange = (lang: string) => {
    dispatch(setLanguage(lang));
    i18n.changeLanguage(lang);
  };

  return (
    <div className="min-h-screen">
      <header className="bg-cyan-600 text-white p-4 shadow-lg">
        <div className="container mx-auto flex justify-between items-center">
          <h1 className="text-2xl font-bold">{t('app.name')}</h1>
          <nav className="flex gap-4 items-center">
            <a href="/" className="hover:underline">
              {t('nav.home')}
            </a>
            <a href="/symptom-checker" className="hover:underline">
              {t('nav.symptomChecker')}
            </a>
            <a href="/alerts" className="hover:underline">
              {t('nav.alerts')}
            </a>
            {token && (
              <>
                <a href="/analytics" className="hover:underline">
                  {t('nav.analytics')}
                </a>
                {user?.role === 'ADMIN' && (
                  <a href="/admin" className="hover:underline">
                    {t('nav.admin')}
                  </a>
                )}
              </>
            )}
            <div className="flex gap-2 items-center">
              <select
                value={language}
                onChange={(e) => handleLanguageChange(e.target.value)}
                className="bg-white text-gray-900 px-2 py-1 rounded text-sm"
              >
                <option value="en">EN</option>
                <option value="hi">HI</option>
                <option value="bn">BN</option>
                <option value="ta">TA</option>
                <option value="as">AS</option>
              </select>
              <button
                onClick={handleThemeToggle}
                className="bg-white text-gray-900 px-3 py-1 rounded text-sm"
              >
                {theme === 'light' ? '🌙' : '☀️'}
              </button>
            </div>
            {token ? (
              <button
                onClick={() => dispatch(logout())}
                className="hover:underline"
              >
                {t('nav.logout')}
              </button>
            ) : (
              <a href="/login" className="hover:underline">
                {t('nav.login')}
              </a>
            )}
          </nav>
        </div>
      </header>
      <main>
        <Outlet />
      </main>
    </div>
  );
}

export default App;
