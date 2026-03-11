import Head from 'next/head';
import Layout from '../components/Layout';

export default function Home() {
  return (
    <Layout>
      <Head>
        <title>ShuttleCompete Dashboard</title>
      </Head>
      <div className="p-6">
        <h1 className="text-2xl font-bold">Welcome to ShuttleCompete</h1>
        <p className="mt-2 text-gray-600">Manage your tournaments, players, and more.</p>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-6">
          {/* Add feature cards here */}
        </div>
      </div>
    </Layout>
  );
}