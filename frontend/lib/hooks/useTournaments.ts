import { useQuery } from 'react-query';
import api from '../api';

export const useTournaments = () => {
  return useQuery('tournaments', async () => {
    const { data } = await api.get('/api/v1/tournaments');
    return data;
  });
};