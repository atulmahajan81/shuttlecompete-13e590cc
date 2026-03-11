import { useState } from 'react';
import axios from 'axios';
import Head from 'next/head';
import Layout from '../../components/Layout';

const CreateTournament = () => {
  const [name, setName] = useState('');
  const [date, setDate] = useState('');
  const [location, setLocation] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await axios.post('/api/v1/tournaments', { name, date, location });
      // Redirect or show success message
    } catch (error) {
      setError('Failed to create tournament');
    }
  };

  return (
    <Layout>
      <Head>
        <title>Create Tournament - ShuttleCompete</title>
      </Head>
      <div className="p-6">
        <h1 className="text-2xl font-bold">Create a New Tournament</h1>
        <form onSubmit={handleSubmit} className="mt-4">
          {error && <p className="text-red-500">{error}</p>}
          <input
            type="text"
            placeholder="Tournament Name"
            value={name}
            onChange={(e) => setName(e.target.value)}
            className="block w-full mb-3 p-2 border rounded"
          />
          <input
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            className="block w-full mb-3 p-2 border rounded"
          />
          <input
            type="text"
            placeholder="Location"
            value={location}
            onChange={(e) => setLocation(e.target.value)}
            className="block w-full mb-3 p-2 border rounded"
          />
          <button type="submit" className="bg-blue-500 text-white p-2 rounded">Create</button>
        </form>
      </div>
    </Layout>
  );
};

export default CreateTournament;