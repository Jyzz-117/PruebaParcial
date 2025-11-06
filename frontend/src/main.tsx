import React from 'react';
import ReactDOM from 'react-dom/client';
import { DashboardPage } from './presentation/pages/DashboardPage';
import './presentation/styles/index.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <DashboardPage />
  </React.StrictMode>
);


