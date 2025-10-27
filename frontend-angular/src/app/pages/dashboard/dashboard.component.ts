import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { ChartConfiguration, ChartData, ChartType, Chart, registerables } from 'chart.js';
import { NgChartsModule } from 'ng2-charts';
import { DashboardService } from '../../services/dashboard.service';
import { DashboardResponse, CategoriaChartData, AreaChartData } from '../../models/dashboard.model';

Chart.register(...registerables);

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterModule, NgChartsModule],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  dashboardData: DashboardResponse | null = null;
  loading = true;
  error: string | null = null;

  categoriasChartData: ChartData<'pie'> = {
    labels: [],
    datasets: [{
      data: [],
      backgroundColor: [
        '#FF6384',
        '#36A2EB',
        '#FFCE56',
        '#4BC0C0',
        '#9966FF',
        '#FF9F40'
      ]
    }]
  };

  areasChartData: ChartData<'bar'> = {
    labels: [],
    datasets: [{
      label: 'Quantidade',
      data: [],
      backgroundColor: '#36A2EB',
      borderColor: '#36A2EB',
      borderWidth: 1
    }]
  };

  categoriasChartOptions: ChartConfiguration['options'] = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
      },
      title: {
        display: true,
        text: 'Distribuição por Categoria'
      }
    }
  };

  areasChartOptions: ChartConfiguration['options'] = {
    responsive: true,
    plugins: {
      legend: {
        display: false
      },
      title: {
        display: true,
        text: 'Distribuição por Área Responsável'
      }
    },
    scales: {
      y: {
        beginAtZero: true
      }
    }
  };

  constructor(private dashboardService: DashboardService) { }

  ngOnInit(): void {
    this.loadDashboardData();
  }

  loadDashboardData(): void {
    this.loading = true;
    this.error = null;

    this.dashboardService.getDashboardData().subscribe({
      next: (data) => {
        this.dashboardData = data;
        this.updateChartData();
        this.loading = false;
      },
      error: (error) => {
        console.error('Erro ao carregar dados do dashboard:', error);
        this.error = 'Erro ao carregar dados do dashboard';
        this.loading = false;
      }
    });
  }

  updateChartData(): void {
    if (!this.dashboardData || !this.dashboardData.categorias || !this.dashboardData.areas) return;

    const categoriasLabels = Object.keys(this.dashboardData.categorias);
    const categoriasValues = Object.values(this.dashboardData.categorias);
    
    this.categoriasChartData = {
      labels: categoriasLabels,
      datasets: [{
        data: categoriasValues,
        backgroundColor: [
          '#FF6384',
          '#36A2EB',
          '#FFCE56',
          '#4BC0C0',
          '#9966FF',
          '#FF9F40'
        ]
      }]
    };

    const areasLabels = Object.keys(this.dashboardData.areas);
    const areasValues = Object.values(this.dashboardData.areas);
    
    this.areasChartData = {
      labels: areasLabels,
      datasets: [{
        label: 'Quantidade',
        data: areasValues,
        backgroundColor: '#36A2EB',
        borderColor: '#36A2EB',
        borderWidth: 1
      }]
    };
  }

  formatDate(dateString: string): string {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR');
  }

  formatText(text: string, maxLength: number = 100): string {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
  }

  getTotalCategorias(): number {
    return this.dashboardData?.categorias ? Object.keys(this.dashboardData.categorias).length : 0;
  }

  getTotalAreas(): number {
    return this.dashboardData?.areas ? Object.keys(this.dashboardData.areas).length : 0;
  }

  getTotalManifestacoesRecentes(): number {
    return this.dashboardData?.ultimasManifestacoes ? this.dashboardData.ultimasManifestacoes.length : 0;
  }
}
