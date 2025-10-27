import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { MatIconModule } from '@angular/material/icon';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { InsightsService } from '../../services/insights.service';
import { InsightsResponse } from '../../models/insights.model';

@Component({
  selector: 'app-insights',
  standalone: true,
  imports: [
    CommonModule, 
    RouterModule, 
    MatIconModule, 
    MatCardModule, 
    MatButtonModule,
    MatProgressSpinnerModule
  ],
  templateUrl: './insights.component.html',
  styleUrls: ['./insights.component.css']
})
export class InsightsComponent implements OnInit {
  insightsData: InsightsResponse | null = null;
  loading = false;
  error: string | null = null;

  constructor(private insightsService: InsightsService) { }

  ngOnInit(): void {
    this.loadInsights();
  }

  loadInsights(): void {
    this.loading = true;
    this.error = null;

    this.insightsService.getInsights().subscribe({
      next: (data) => {
        this.insightsData = data;
        this.loading = false;
      },
      error: (error) => {
        console.error('Erro ao carregar insights:', error);
        this.error = 'Erro ao carregar insights estratégicos';
        this.loading = false;
      }
    });
  }

  refreshInsights(): void {
    this.loadInsights();
  }

  formatProcessingTime(ms: number): string {
    if (ms < 1000) {
      return `${ms}ms`;
    }
    return `${(ms / 1000).toFixed(1)}s`;
  }
}
