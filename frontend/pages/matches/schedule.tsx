import { useState } from 'react';
import axios from 'axios';
import Head from 'next/head';
import Layout from '../../components/Layout';

const ScheduleMatch = () => {
  const [tournamentId, setTournamentId] = useState('');
  const [players, setPlayers] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await axios.post('/api/v1/matches', { tournament_id: tournamentId, players: players.split(',') });
      // Redirect or show success message
    } catch (error) {
      setError('Failed to schedule match');
    }
  };

  return (
    <Layout>
      <Head>
        <title>Schedule Match - ShuttleCompete</title>
      </Head>
      <div className="p-6">
        <h1 className="text-2xl font-bold">Schedule a New Match</h1>
        <form onSubmit={handleSubmit} className="mt-4">
          {error && <p className="text-red-500">{error}</p>}
          <input
            type="text"
            placeholder="Tournament ID"
            value={tournamentId}
            onChange={(e) => setTournamentId(e.target.value)}
            className="block w-full mb-3 p-2 border rounded"
          />
          <input
            type="text"
            placeholder="Players (comma-separated)"
            value={players}
            onChange={(e) => setPlayers(e.target.value)}
            className="block w-full mb-3 p-2 border rounded"
          />
          <button type="submit" className="bg-blue-500 text-white p-2 rounded">Schedule</button>
        </form>
      </div>
    </Layout>
  );
};

export default ScheduleMatch;