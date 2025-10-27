import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';
import { InsightsResponse } from '../models/insights.model';

@Injectable({
  providedIn: 'root'
})
export class InsightsService {
  private apiUrl = `${environment.apiUrl}`;

  constructor(private http: HttpClient) { }

  getInsights(): Observable<InsightsResponse> {
    return this.http.get<InsightsResponse>(`${this.apiUrl}/dashboard/insights`);
  }
}
