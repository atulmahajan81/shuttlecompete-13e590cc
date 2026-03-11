import { useMatches } from '../../lib/hooks/useMatches';
import MatchCard from '../../components/MatchCard';
import Layout from '../../components/Layout';
import LoadingSpinner from '../../components/LoadingSpinner';
import Head from 'next/head';

const Matches = () => {
  const { data, isLoading, error } = useMatches();

  if (isLoading) return <LoadingSpinner />;
  if (error) return <p className="text-red-500">Failed to load matches</p>;

  return (
    <Layout>
      <Head>
        <title>Matches - ShuttleCompete</title>
      </Head>
      <div className="p-6">
        <h1 className="text-2xl font-bold">Matches</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-6">
          {data?.matches.length ? (
            data.matches.map((match) => <MatchCard key={match.id} match={match} />)
          ) : (
            <p>No matches available.</p>
          )}
        </div>
      </div>
    </Layout>
  );
};

export default Matches;