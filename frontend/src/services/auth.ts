import api from './api';
import { AuthTokens, LoginPayload, RegisterPayload, User } from '../types';

export const authService = {
  async register(payload: RegisterPayload): Promise<User> {
    const res = await api.post<User>('/auth/register', payload);
    return res.data;
  },

  async login(payload: LoginPayload): Promise<AuthTokens> {
    const res = await api.post<AuthTokens>('/auth/login', payload);
    return res.data;
  },

  async getMe(): Promise<User> {
    const res = await api.get<User>('/auth/me');
    return res.data;
  },

  async refresh(refreshToken: string): Promise<AuthTokens> {
    const res = await api.post<AuthTokens>('/auth/refresh', { refresh_token: refreshToken });
    return res.data;
  },
};
