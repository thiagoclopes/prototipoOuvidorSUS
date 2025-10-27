import { Routes } from '@angular/router';
import { HomeComponent } from './pages/home/home.component';
import { ManifestacoesComponent } from './pages/manifestacoes/manifestacoes.component';
import { DashboardComponent } from './pages/dashboard/dashboard.component';
import { InsightsComponent } from './pages/insights/insights.component';
import { SobreComponent } from './pages/sobre/sobre.component';

export const routes: Routes = [
  { path: '', component: HomeComponent },
  { path: 'manifestacoes', component: ManifestacoesComponent },
  { path: 'dashboard', component: DashboardComponent },
  { path: 'insights', component: InsightsComponent },
  { path: 'sobre', component: SobreComponent },
  { path: '**', redirectTo: '' }
];
