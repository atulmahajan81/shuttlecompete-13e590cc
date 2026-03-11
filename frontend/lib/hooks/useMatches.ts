import { useQuery } from 'react-query';
import api from '../api';

export const useMatches = () => {
  return useQuery('matches', async () => {
    const { data } = await api.get('/api/v1/matches');
    return data;
  });
};