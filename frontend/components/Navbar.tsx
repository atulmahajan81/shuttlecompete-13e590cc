import Link from 'next/link';

const Navbar = () => {
  return (
    <nav className="bg-white shadow">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex">
            <Link href="/" className="text-xl font-bold text-indigo-600">
              ShuttleCompete
            </Link>
          </div>
          <div className="flex space-x-4">
            <Link href="/tournaments" className="text-gray-800 hover:text-indigo-600">
              Tournaments
            </Link>
            <Link href="/matches" className="text-gray-800 hover:text-indigo-600">
              Matches
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;