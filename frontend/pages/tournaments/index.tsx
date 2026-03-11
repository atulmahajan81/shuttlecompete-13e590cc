import { useTournaments } from '../../lib/hooks/useTournaments';
import TournamentCard from '../../components/TournamentCard';
import Layout from '../../components/Layout';
import LoadingSpinner from '../../components/LoadingSpinner';
import Head from 'next/head';

const Tournaments = () => {
  const { data, isLoading, error } = useTournaments();

  if (isLoading) return <LoadingSpinner />;
  if (error) return <p className="text-red-500">Failed to load tournaments</p>;

  return (
    <Layout>
      <Head>
        <title>Tournaments - ShuttleCompete</title>
      </Head>
      <div className="p-6">
        <h1 className="text-2xl font-bold">Tournaments</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-6">
          {data?.tournaments.length ? (
            data.tournaments.map((tournament) => <TournamentCard key={tournament.id} tournament={tournament} />)
          ) : (
            <p>No tournaments available.</p>
          )}
        </div>
      </div>
    </Layout>
  );
};

export default Tournaments;